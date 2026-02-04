from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Projects(BaseModel):
    user_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    color_code: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadProjects(BaseModel):
    user_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    color_code: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Tasks(BaseModel):
    user_id: Optional[Union[int, float]]=None
    project_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    due_date_dt: Optional[datetime.date]=None
    priority_level: Optional[Union[int, float]]=None
    is_completed: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadTasks(BaseModel):
    user_id: Optional[Union[int, float]]=None
    project_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    due_date_dt: Optional[datetime.date]=None
    priority_level: Optional[Union[int, float]]=None
    is_completed: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostProjects(BaseModel):
    user_id: Optional[Any]=None
    title: Optional[str]=None
    color_code: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTasks(BaseModel):
    user_id: Optional[Any]=None
    project_id: Optional[Any]=None
    title: Optional[str]=None
    due_date_dt: Optional[Any]=None
    priority_level: Optional[Any]=None
    is_completed: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Any = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProjectsId(BaseModel):
    id: Any = Field(...)
    user_id: Optional[Any]=None
    title: Optional[str]=None
    color_code: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTasksId(BaseModel):
    id: Any = Field(...)
    user_id: Optional[Any]=None
    project_id: Optional[Any]=None
    title: Optional[str]=None
    due_date_dt: Optional[Any]=None
    priority_level: Optional[Any]=None
    is_completed: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProjectsIdQueryParams(BaseModel):
    """Query parameter validation for get_projects_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProjectsIdQueryParams(BaseModel):
    """Query parameter validation for delete_projects_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTasksIdQueryParams(BaseModel):
    """Query parameter validation for get_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTasksIdQueryParams(BaseModel):
    """Query parameter validation for delete_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
