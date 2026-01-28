import os
from dotenv import load_dotenv
from keycloak import KeycloakOpenID, KeycloakGetError, KeycloakAdmin, KeycloakOpenIDConnection

from datetime import datetime

from fastapi import APIRouter, HTTPException, Query, File, UploadFile, Request
from fastapi.responses import FileResponse

from config import secret_data

from config.database import activityDB
from models.activity_model import ActivityModel
from schemas.activity_schemas import activities_serializer
from typing import Optional, List
import uuid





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


# Global variables
mainPhotoPath = "./activity_photos/"
if not os.path.exists(mainPhotoPath):
    os.mkdir(mainPhotoPath)


activity_api_router = APIRouter()

@activity_api_router.get("/activities/", tags=["Activities"])
async def get_activities(request: Request):
    if check_endpoint_security(request.headers.get("token"), "admin_harvestor"):
        activities_data = activities_serializer(activityDB.find())
        sorted_data = sorted(activities_data, reverse=True, key=lambda x: x['time'])  # sort data by time
        # Convert time format to desired format
        for activity in sorted_data:
            activity["time"] = datetime_formating(activity["time"])
        return sorted_data


@activity_api_router.get("/activities/{division_id}", tags=["Activities"])
async def get_activities_by_division(division_id: str):
    activities_data = activities_serializer(activityDB.find({"division_id": division_id}))
    sorted_data = sorted(activities_data, reverse=True, key=lambda x: x['time']) # sort data by time

    # Convert time format to desired format
    for activity in sorted_data:
        activity["time"] = datetime_formating(activity["time"])

    return sorted_data

@activity_api_router.get("/activity/{id}/{division_id}", tags=["Activities"])
async def get_activity_by_id(id: str, division_id: str, request: Request):
    if check_endpoint_security(request.headers.get("token"), "default-roles-harvestor"):
        activity = activities_serializer(activityDB.find({"_id": id, "division_id": division_id}))
        if activity:
            activity = activity[0]
            if not os.path.exists(mainPhotoPath + activity["id"]):
                os.mkdir(mainPhotoPath + activity["id"])

            activity["time"] = datetime_formating(activity["time"])

            photos = os.listdir(mainPhotoPath + activity["id"])
            activity["photos"] = []
            for photo in photos:
                activity["photos"].append(photo)
            return activity
        else:
            return {"status": 404, "message": "Activity not found"}


@activity_api_router.get("/activity/{id}", tags=["Activities"])
async def get_activity_by_id(id: str, request: Request):
    if check_endpoint_security(request.headers.get("token"), "default-roles-harvestor"):
        activity = activities_serializer(activityDB.find({"_id": id}))
        if activity:
            activity = activity[0]
            if not os.path.exists(mainPhotoPath + activity["id"]):
                os.mkdir(mainPhotoPath + activity["id"])

            activity["time"] = datetime_formating(activity["time"])

            photos = os.listdir(mainPhotoPath + activity["id"])
            activity["photos"] = []
            for photo in photos:
                activity["photos"].append(photo)
            return activity
        else:
            return {"status": 404, "message": "Activity not found"}


@activity_api_router.get("/activity_photos/{id}/{photo_filename}", tags=["Activities"])
async def get_activity_photo(photo_filename: str, id: str):
    photo_path = str(mainPhotoPath) + str(id) + "/" + str(photo_filename)

    if os.path.isfile(photo_path):
        return FileResponse(photo_path)
    else:
        raise HTTPException(status_code=404, detail="Photo not found")

@activity_api_router.delete("/activity_photos/{id}/{photo_filename}", tags=["Activities"])
async def delete_activity_photo(photo_filename: str, id: str):
    photo_path = str(mainPhotoPath) + str(id) + "/" + str(photo_filename)

    if os.path.isfile(photo_path):
        os.remove(photo_path)
        return {"status": 200, "message": "Photo deleted successfully"}
    else:
        raise HTTPException(status_code=404, detail="Photo not found")


@activity_api_router.post("/activity_upload/{id}", tags=["Activities"])
async def upload_files(file: UploadFile, id: str):
    filePathToSave = mainPhotoPath + id
    if not os.path.exists(filePathToSave):
        os.mkdir(filePathToSave)

    # howManyFiles = len([f for f in listdir(local_path) if isfile(join(local_path, f))])
    local_filename = filePathToSave + "/" + str(uuid.uuid4()) + ".jpeg"
    with open(local_filename, "wb") as binary_file:
        content = await file.read()  # async read
        binary_file.write(content)  # async write
    filename = local_filename + ".jpeg"
    return {"filename": filename}



@activity_api_router.post("/activity", tags=["Activities"])
async def post_activity(activity: ActivityModel, request: Request):
    if check_endpoint_security(request.headers.get("token"), "admin_harvestor"):
        activity_dict = activity.dict()
        activity_dict["_id"] = str(uuid.uuid4())
        _id = activityDB.insert_one(dict(activity_dict))
        activity_dict["status"] = 201
        return activity_dict

@activity_api_router.delete("/activity/{id}", tags=["Activities"])
async def delete_activity(id: str, request: Request):

    if check_endpoint_security(request.headers.get("token"), "admin_harvestor"):
        activityDB.delete_one({"_id": id})
        return {"status": 200, "message": "Activity deleted successfully"}

@activity_api_router.put("/activity/{id}", tags=["Activities"])
async def put_activity(id: str, updated_activity: ActivityModel, request: Request):

    if check_endpoint_security(request.headers.get("token"), "default-roles-harvestor"):
        existing_activity = activityDB.find_one({"_id": id})

        if existing_activity is None:
            raise HTTPException(status_code=404, detail="Activity not found")

        updated_activity_dict = updated_activity.dict()
        activityDB.update_one({"_id": id}, {"$set": updated_activity_dict})
        updated_activity_dict["id"] = id
        updated_activity_dict["status"] = 200

        if updated_activity_dict:
            if not os.path.exists(mainPhotoPath + updated_activity_dict["id"]):
                os.mkdir(mainPhotoPath + updated_activity_dict["id"])
            photos = os.listdir(mainPhotoPath + updated_activity_dict["id"])
            updated_activity_dict["photos"] = []
            for photo in photos:
                updated_activity_dict["photos"].append(photo)
            return updated_activity_dict

        return updated_activity_dict