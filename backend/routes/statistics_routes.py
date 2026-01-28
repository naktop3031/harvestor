from fastapi import APIRouter, HTTPException, Request, Query
from config.database import statisticsDB
from models.statistics_model import GeoModel
from schemas.statistics_schemas import multiple_statistics_serializer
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


statistics_api_router = APIRouter()

@statistics_api_router.get("/stats", tags=["Statistics"])
async def get_multiple_statistics(request: Request):
    if check_endpoint_security(request.headers.get("token"), "default-roles-harvestor"):
        multiple_statistics = multiple_statistics_serializer(statisticsDB.find())
        return multiple_statistics

@statistics_api_router.get("/stats/{id}", tags=["Statistics"])
async def get_statisticsByUser(id: str, request: Request):
    if check_endpoint_security(request.headers.get("token"), "default-roles-harvestor"):
        statistics_data = multiple_statistics_serializer(statisticsDB.find({"keycloak_id": id}))
        return statistics_data[0]


@statistics_api_router.post("/stats", tags=["Statistics"])
async def post_statistics(statistics: GeoModel, request: Request):
    if check_endpoint_security(request.headers.get("token"), "default-roles-harvestor"):
        statistics_data = multiple_statistics_serializer(statisticsDB.find({"keycloak_id": statistics.keycloak_id}))
        if (statistics_data == []):
            statistics_dict = statistics.dict()
            statistics_dict["_id"] = str(uuid.uuid4())
            _id = statisticsDB.insert_one(dict(statistics_dict))
            statistics_data = multiple_statistics_serializer(statisticsDB.find({"_id": _id.inserted_id}))
            return statistics_dict