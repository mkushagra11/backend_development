from fastapi import FastAPI, HTTPException, File, UploadFile, Depends, Form, Request

from app.config.app_config import getAppConfig
from app.schemas import PostCreate, QueryParams
from app.db import  Post, create_db_and_tables, get_async_session
from sqlalchemy.ext.asyncio import AsyncSession
from contextlib import asynccontextmanager
from sqlalchemy import select
from typing import Annotated
from app.routing import todo, auth
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from dotenv import load_dotenv
import os


@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_db_and_tables()
    yield


app = FastAPI(lifespan=lifespan)
app.include_router(todo.router, prefix="/api")
app.include_router(auth.router, prefix="/api")
load_dotenv()
# @app.get("/home")
# def hello_world():
#     return {"message": "Hello World"} #JSON objects

# text_post = {
#     "1": {
#         "title": "New Post",
#         "content": "This is a cool post"
#     },
#     "2": {
#         "title": "Python Tips",
#         "content": "Learn list comprehensions to write cleaner Python code."
#     },
#     "3": {
#         "title": "Backend Development",
#         "content": "REST APIs are a common way to communicate between services."
#     },
#     "4": {
#         "title": "Database Design",
#         "content": "Indexes improve query performance but increase write overhead."
#     },
#     "5": {
#         "title": "Cloud Computing",
#         "content": "Containers help package applications consistently across environments."
#     },
#     "6": {
#         "title": "System Design",
#         "content": "Caching can significantly reduce database load."
#     },
#     "7": {
#         "title": "Machine Learning",
#         "content": "Feature engineering often has a big impact on model performance."
#     },
#     "8": {
#         "title": "DevOps",
#         "content": "CI/CD pipelines automate testing and deployment workflows."
#     },
#     "9": {
#         "title": "Microservices",
#         "content": "Service discovery is essential in distributed architectures."
#     },
#     "10": {
#         "title": "Software Testing",
#         "content": "Unit tests help catch bugs early in development."
#     }
# }
#
# @app.get("/post")
# def get_all_posts(limit: int = None):
#     if limit and limit <= len(text_post.values()):
#         return list(text_post.values())[:limit]
#     return text_post
#
# @app.get("/post/{post_id}")
# def get_posts(post_id):
#     if post_id not in text_post:
#         raise HTTPException(404,"Post not found")
#     return text_post.get(post_id)
#
# @app.post("/posts", status_code= 201)
# def create_post(post: PostCreate) -> PostCreate:
#     new_post = {"title": post.title, "content": post.content}
#     text_post[str(len(list(text_post.keys())) + 1)] = new_post
#     print(text_post)
#     return new_post

# @app.post("/upload")
# async def upload_file(
#                  file: UploadFile = File(...),
#                  caption: str = Form(""),
#                  session: AsyncSession = Depends(get_async_session)):
#     post  = Post(
#         caption=caption,
#         url = "url dummy",
#         file_type = "photo",
#         file_name = "dummy name"
#     )
#     session.add(post)
#     await session.commit()
#     await session.refresh(post)
#     return post
#
# @app.get("/feed")
# async def get_feed(session: AsyncSession = Depends(get_async_session)):
#     result = await session.execute(select(Post).order_by(Post.created_at.desc()))# filter_by(is_active = True)
#     posts = [row[0] for row in result.all()]
#     post_data = []
#     for post in posts:
#         post_data.append(
#             {
#                 "id": str(post.id),
#                 "caption": post.caption,
#                 "url": post.url,
#                 "file_type":post.file_type,
#                 "file_name": post.file_name,
#                 "created_at": post.created_at.isoformat()
#             }
#         )
#     return {"posts": post_data}
@app.exception_handler(RequestValidationError)
async def validation_exception_error(request, exc):
    errors = {}
    for err in exc.errors():
        print(f"the error is {err}")
        errors[err["loc"][-1]] = err["msg"] # loc has tuple (body, content)
    return JSONResponse({"message": "Validation Error","errors": errors}, status_code = 422)


@app.get("/query")
def root(query: Annotated[QueryParams, Depends()]):
    # params = request.query_params
    return {"message": "Hello, Fast Api", "params": {"name": query.name, "age": query.age, "mobile": query.mobile}}



@app.get("/")
def root():
    config = getAppConfig()
    return {"message": "Hello , FastAPi",
            "app_name": config.app_name,
            "app_env": config.app_env,
            "database_url": config.database_url,
            }


