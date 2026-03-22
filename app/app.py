from fastapi import FastAPI, APIRouter

from app.api.v1 import controller
from app.core.configuration import configuration
from app.core.handler import register_exception_handlers

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(controller.router, tags=["Controller"])

app = FastAPI(title=configuration.app_name)

app.include_router(api_router)

register_exception_handlers(app)