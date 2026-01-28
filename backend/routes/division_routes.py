from fastapi import APIRouter, HTTPException, Request, Query
from config.database import divisionsDB
from models.division_model import DivisionModel
from schemas.divisions_schemas import multiple_divisions_serializer
from typing import Optional
import uuid
from dotenv import load_dotenv
from keycloak import KeycloakOpenID, KeycloakGetError, KeycloakAdmin, KeycloakOpenIDConnection
import os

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


divisions_api_router = APIRouter()

@divisions_api_router.get("/divisions", tags=["Divisions"])
async def get_multiple_divisions(request: Request):
    if check_endpoint_security(request.headers.get("token"), "default-roles-harvestor"):
        multiple_divisions = multiple_divisions_serializer(divisionsDB.find())
        return multiple_divisions


@divisions_api_router.get("/divisions/user/{id}", tags=["Divisions"])
async def get_divisions_by_user(id: str, request: Request):
    if check_endpoint_security(request.headers.get("token"), "default-roles-harvestor"):
        divisions_data = multiple_divisions_serializer(
            divisionsDB.find({"list_id_users": {"$in": [id]}})
        )

        if not divisions_data:
            raise HTTPException(status_code=404, detail="No divisions found for the user")

        return divisions_data


@divisions_api_router.get("/divisions/{id}", tags=["Divisions"])
async def get_division_by_id(id: str):
    divisions_data = multiple_divisions_serializer(
        divisionsDB.find({"_id": id})
    )

    if not divisions_data:
        raise HTTPException(status_code=404, detail="No divisions found for the id")
    return divisions_data[0]


@divisions_api_router.post("/divisions", tags=["Divisions"])
async def post_divisions(divisions: DivisionModel, request: Request):
    if check_endpoint_security(request.headers.get("token"), "admin_harvestor"):
        divisions_dict = divisions.dict()
        divisions_dict["_id"] = str(uuid.uuid4())
        _id = divisionsDB.insert_one(dict(divisions_dict))
        divisions_data = multiple_divisions_serializer(divisionsDB.find({"_id": _id.inserted_id}))
        return divisions_dict


@divisions_api_router.put("/divisions/{id}", tags=["Divisions"])
async def put_division(id: str, updated_division: DivisionModel, request: Request):
    if check_endpoint_security(request.headers.get("token"), "admin_harvestor"):
        existing_division = divisionsDB.find_one({"_id": id})

        if existing_division is None:
            raise HTTPException(status_code=404, detail="Division not found")

        updated_division_dict = updated_division.dict()
        finished_division = divisionsDB.update_one({"_id": id}, {"$set": updated_division_dict})
        updated_division_dict["_id"] = id
        updated_division_dict["status"] = 200
        return updated_division_dict

@divisions_api_router.delete("/divisions/{id}", tags=["Divisions"])
async def delete_division(id: str, request: Request):
    if check_endpoint_security(request.headers.get("token"), "admin_harvestor"):
        divisionsDB.delete_one({"_id": id})
        return {"status": 200, "message": "Division deleted successfully"}