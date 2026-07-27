from pydantic import BaseModel


class TaskCreate(BaseModel):
    title: str
    done: bool


class TaskUpdate(BaseModel):
    title: str
    done: bool