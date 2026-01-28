from fastapi import APIRouter, HTTPException, Request, Query
from config.database import shippingsDB
from models.shipping_model import ShippingModel
from schemas.shipping_schemas import multiple_shippings_serializer
from typing import Optional
import uuid
import os
from dotenv import load_dotenv
from keycloak import KeycloakOpenID, KeycloakGetError, KeycloakAdmin, KeycloakOpenIDConnection

from config import secret_data


def check_endpoint_security(token: str, desired_role: str):
    try:
        load_dotenv()
        keycloak_openid = KeycloakOpenID(server_url=os.getenv('SERVER_URL'),
                                         client_id=os.getenv('CLIENT_ID'),
                                         realm_name=os.getenv('REALM_NAME'))
        if token is None:
            return {"status": 401, "message": "Token is missing"}
        else:
            userInfo = keycloak_openid.userinfo(token)
            if desired_role not in userInfo['realm_access']['roles']:
                return {"status": 403, "message": "You are not authorized to access this resource"}
            else:
                return True
    except Exception as e:
        print(e)
        return {"status": 500, "message": "Keycloak server is down"}


def datetime_formating(datetime_str: str):
    time_parts = datetime_str.split('.')
    time_without_microseconds = time_parts[0]  # Extract time without microseconds
    formatted_time = f"{time_without_microseconds}.000+00:00"
    datetime_str = formatted_time.replace(' ', 'T')
    return datetime_str

shipping_api_router = APIRouter()

@shipping_api_router.get("/shippings", tags=["Shippings"])
async def get_multiple_shippings(request: Request):
    multiple_shippings = multiple_shippings_serializer(shippingsDB.find())

    # Convert time format to desired format
    for shipping in multiple_shippings:
        shipping["time"] = datetime_formating(shipping["time"])

    return multiple_shippings


@shipping_api_router.get("/shippings/{id}", tags=["Shippings"])
async def get_shipping_by_id(id: str, request: Request):
    shippings_data = multiple_shippings_serializer(
        shippingsDB.find({"_id": id})
    )

    if not shippings_data:
        raise HTTPException(status_code=404, detail="No shippings found for the id")
    else:
        shipping = shippings_data[0]
        shipping["time"] = datetime_formating(shipping["time"])


    return shippings_data[0]


@shipping_api_router.post("/shippings", tags=["Shippings"])
async def post_shippings(shippings: ShippingModel, request: Request):
    shippings_dict = shippings.dict()
    shippings_dict["_id"] = str(uuid.uuid4())
    _id = shippingsDB.insert_one(dict(shippings_dict))
    shippings_data = multiple_shippings_serializer(shippingsDB.find({"_id": _id.inserted_id}))
    return shippings_dict


@shipping_api_router.put("/shippings/{id}", tags=["Shippings"])
async def put_shipping(id: str, updated_shipping: ShippingModel, request: Request):
    if check_endpoint_security(request.headers.get("token"), "default-roles-harvestor"):
        existing_shipping = shippingsDB.find_one({"_id": id})

        if existing_shipping is None:
            raise HTTPException(status_code=404, detail="Shipping not found")

        updated_shipping_dict = updated_shipping.dict()
        finished_shipping = shippingsDB.update_one({"_id": id}, {"$set": updated_shipping_dict})

        updated_shipping_dict["_id"] = id
        updated_shipping_dict["status"] = 200
        return updated_shipping_dict

@shipping_api_router.delete("/shippings/{id}", tags=["Shippings"])
async def delete_shipping(id: str, request: Request):
    if check_endpoint_security(request.headers.get("token"), "default-roles-harvestor"):
        check_endpoint_security(request.headers.get("api_key"))
        shippingsDB.delete_one({"_id": id})
        return {"status": 200, "message": "Shipping deleted successfully"}