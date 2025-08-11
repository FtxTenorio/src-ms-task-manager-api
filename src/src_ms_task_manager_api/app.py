from fastapi import FastAPI

from .modules.tasks.controllers.task_controller import router

app = FastAPI()

app.include_router(router)
