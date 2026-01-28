from fastapi import APIRouter


api_router = APIRouter()

@api_router.get("/")
async def welcome():
    return "this is Harvestor backend and if you don't have an access you shall not pass!"

