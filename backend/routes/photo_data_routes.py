import uuid

from fastapi import APIRouter
from config.database import photoDB
from models.photo_data_model import PhotoData
from schemas.photo_data_schemas import photos_serializer
from bson import ObjectId
from os import listdir
import os
from os.path import isfile, join
from fastapi import FastAPI, File, UploadFile


photo_api_router = APIRouter()

# Global variables
mainPhotoPath = "./images/"
if not os.path.exists(mainPhotoPath):
    os.mkdir(mainPhotoPath)

global_id = ""
filename = ""

#retrieve
@photo_api_router.get("/photo", tags=["Photos"])
async def get_photos():
    photo_data =  photos_serializer(photoDB.find())
    return photo_data


@photo_api_router.get("/photo/{id}", tags=["Photos"])
async def get_photo(id: str):
    photo_data = photos_serializer(photoDB.find({"id": ObjectId(id)}))
    return photo_data


#post
@photo_api_router.post("/photo", tags=["Photos"])
async def post_photo(photo: PhotoData):
    id = photoDB.insert_one(dict(photo))
    photo_data = photos_serializer(photoDB.find({"_id": id.inserted_id}))
    global global_id
    global_id = photo_data[0]["id"]
    filePathToSave = mainPhotoPath + global_id
    if not os.path.exists(filePathToSave):
        os.mkdir(filePathToSave)
    # howManyFiles = len([f for f in listdir(filePathToSave) if isfile(join(filePathToSave, f))])
    photo_id = uuid.uuid1()
    global filename
    filename = filePathToSave + "/" + str(photo_id) + ".jpeg"
    return {"filename": filename, "id": global_id}


@photo_api_router.post("/upload/{id}", tags=["Photos"])
async def upload_files(file: UploadFile, id: str):
    local_path = mainPhotoPath + id
    # howManyFiles = len([f for f in listdir(local_path) if isfile(join(local_path, f))])
    photo_id = uuid.uuid1()
    local_filename = local_path + "/" + str(photo_id) + ".jpeg"
    with open(local_filename, "wb") as binary_file:
        content = await file.read()  # async read
        binary_file.write(content)  # async write
    filename = local_filename + "/" + str(photo_id) + ".jpeg"
    return {"filename": filename}


#put
@photo_api_router.put("/photo/{id}", tags=["Photos"])
async def update_photo(id: str, photo: PhotoData):
    photoDB.find_one_and_update({"_id": ObjectId(id)}, {
      "$set": dict(photo)
    })
    photo_data = photos_serializer(photoDB.find({"_id": ObjectId(id)}))
    return photo_data


#delete
@photo_api_router.delete("/photo/{id}", tags=["Photos"])
async def delete_photo(id: str):
    photo_data = photoDB.find_one_and_delete({"_id": ObjectId(id)})
    if photo_data:
        deleted = True
    else:
        deleted = False
    return {"status": "ok", "deleted": deleted}