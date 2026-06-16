from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm.session import Session

from app.database.db import get_db
from app.database.schema import ToDoSchema
from app.dependencies import authenticate_user
from app.models.todo import CreateToDo, UpdateToDo

router = APIRouter(prefix="/todo", dependencies=[Depends(authenticate_user)])


@router.get("/")
def index(db: Annotated[Session, Depends(get_db)]):
    sql_qry = select(ToDoSchema.id, ToDoSchema.content, ToDoSchema.is_completed)
    todos = db.execute(sql_qry).mappings().all()
    # todos = db.query(ToDoSchema).all()
    return {"message": " This is ToDo page", "Todos Data":todos}

@router.post("/")
def store_todo(item: CreateToDo, db: Annotated[Session, Depends(get_db)]):
    todo = ToDoSchema(content=item.content, is_completed = item.is_completed)
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return {"message": "Create a new TODO item", "item" :todo}


@router.put("/{todo_id}")
def update_todo(todo_id: int, item: UpdateToDo, db: Annotated[Session, Depends(get_db)]):
    todo = db.get(ToDoSchema, todo_id)
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")

    update_data = item.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(todo, key, value)

    db.commit()
    db.refresh(todo)
    return {"message": "Update TODO item", "item": todo}


@router.delete("/{todo_id}")
def delete_todo(todo_id: int, db: Annotated[Session, Depends(get_db)]):
    todo = db.get(ToDoSchema, todo_id)
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")

    db.delete(todo)
    db.commit()
    return {"message": "Delete TODO item", "id": todo_id}

