from fastapi import FastAPI, Response
from starlette.middleware.cors import CORSMiddleware
from fastapi import FastAPI, File, UploadFile
from os import listdir
import os
from os.path import isfile, join

from routes.photo_data_routes import photo_api_router
from routes.routes import api_router
from routes.activity_routes import activity_api_router
from routes.user_routes import user_api_router
from routes.statistics_routes import statistics_api_router
from routes.division_routes import divisions_api_router
from routes.shipping_routes import shipping_api_router

app = FastAPI()

app.include_router(photo_api_router)
app.include_router(api_router)
app.include_router(user_api_router)
app.include_router(activity_api_router)
app.include_router(statistics_api_router)
app.include_router(divisions_api_router)
app.include_router(shipping_api_router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
