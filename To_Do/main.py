from fastapi import FastAPI
from routes.todo_routes import router as task_router

app = FastAPI(title='Task Manager(To-Do list)')

app.include_router(task_router)