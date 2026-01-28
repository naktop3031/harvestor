from fastapi import APIRouter, HTTPException, Request
from config.database import userDB
from models.user_model import UserModel
from schemas.user_schemas import users_serializer
from typing import Optional
import uuid


user_api_router = APIRouter()

@user_api_router.get("/users", tags=["Users"])
async def get_users():
    users_data = users_serializer(userDB.find())
    return users_data

@user_api_router.post("/user", tags=["Users"])
async def check_user(request: Request, user: UserModel):
    request_data = await request.json()
    user_data = users_serializer(userDB.find({"mail": request_data["mail"]}))

    if user_data:
        return user_data
    else:
        # register the user
        user_dict = user.dict()
        user_dict["_id"] = str(uuid.uuid4())
        user_dict["mail"] = request_data["mail"]
        user_dict["first_name"] = request_data["first_name"]
        user_dict["last_name"] = request_data["last_name"]

        _id = userDB.insert_one(dict(user_dict))
        user_data = users_serializer(userDB.find({"_id": _id.inserted_id}))
        return user_dict


@user_api_router.post("/user/register", tags=["Users"])
async def post_user(user: UserModel):
    user_dict = user.dict()
    user_dict["_id"] = str(uuid.uuid4())
    _id = userDB.insert_one(dict(user_dict))
    user_data = users_serializer(userDB.find({"_id": _id.inserted_id}))
    return user_dict


def update_user(id: str, stats_id: Optional[str] = None):
    user = get_user_by_id(id) # TODO: get the user from the database or wherever it's stored
    if stats_id:
        user.stats_id = stats_id
    # save the updated user back to the database or wherever it's stored
