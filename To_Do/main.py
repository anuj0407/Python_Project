from fastapi import FastAPI
from routes.todo_routes import router as task_router
from routes.users_routes import router as user_router

app = FastAPI(title='Task Manager(To-Do list)')

app.include_router(task_router)
app.include_router(user_router)