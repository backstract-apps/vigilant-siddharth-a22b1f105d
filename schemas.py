from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    id: str
    email: str
    name: str
    password_hash: str
    created_at: datetime.time
    updated_at: datetime.time


class ReadUsers(BaseModel):
    id: str
    email: str
    name: str
    password_hash: str
    created_at: datetime.time
    updated_at: datetime.time
    class Config:
        from_attributes = True


class Projects(BaseModel):
    id: str
    name: str
    description: Optional[str]=None
    owner_id: str
    created_at: datetime.time
    updated_at: datetime.time


class ReadProjects(BaseModel):
    id: str
    name: str
    description: Optional[str]=None
    owner_id: str
    created_at: datetime.time
    updated_at: datetime.time
    class Config:
        from_attributes = True


class Tasks(BaseModel):
    id: str
    title: str
    description: Optional[str]=None
    due_date: Optional[datetime.time]=None
    priority: str
    status: str
    project_id: Optional[str]=None
    assigned_to_id: Optional[str]=None
    created_by_id: str
    created_at: datetime.time
    updated_at: datetime.time


class ReadTasks(BaseModel):
    id: str
    title: str
    description: Optional[str]=None
    due_date: Optional[datetime.time]=None
    priority: str
    status: str
    project_id: Optional[str]=None
    assigned_to_id: Optional[str]=None
    created_by_id: str
    created_at: datetime.time
    updated_at: datetime.time
    class Config:
        from_attributes = True




class PostBlocks(BaseModel):
    type: Optional[str]=None
    content: Optional[str]=None
    properties: Optional[Any]=None
    order: Optional[Union[int, float]]=None
    parent_id: Optional[Any]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutBlocksId(BaseModel):
    id: Optional[Any]=None
    page_id: Optional[Any]=None
    type: Optional[str]=None
    content: Optional[str]=None
    properties: Optional[Any]=None
    order: Optional[Union[int, float]]=None
    parent_id: Optional[Any]=None
    created_by: Optional[Any]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostPages(BaseModel):
    title: Optional[str]=None
    parent_id: Optional[Any]=None
    is_public: Optional[bool]=None
    cover_image: Optional[str]=None
    icon: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutPagesId(BaseModel):
    id: Optional[Any]=None
    title: Optional[str]=None
    workspace_id: Optional[Any]=None
    parent_id: Optional[Any]=None
    created_by: Optional[Any]=None
    is_public: Optional[bool]=None
    cover_image: Optional[str]=None
    icon: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostWorkspaceMembers(BaseModel):
    role: Optional[str]=None
    joined_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutWorkspaceMembersId(BaseModel):
    id: Optional[Any]=None
    workspace_id: Optional[Any]=None
    user_id: Optional[Any]=None
    role: Optional[str]=None
    joined_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutWorkspacesId(BaseModel):
    id: Optional[Any]=None
    name: Optional[str]=None
    description: Optional[str]=None
    owner_id: Optional[Any]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostWorkspaces(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutDatabasesId(BaseModel):
    id: Optional[Any]=None
    page_id: Optional[Any]=None
    name: Optional[str]=None
    view_type: Optional[str]=None
    properties: Optional[Any]=None
    created_by: Optional[Any]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    name: Optional[str]=None
    avatar_url: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[Any]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    name: Optional[str]=None
    avatar_url: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostDatabaseItems(BaseModel):
    properties: Optional[Any]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutDatabaseItemsId(BaseModel):
    id: Optional[Any]=None
    database_id: Optional[Any]=None
    properties: Optional[Any]=None
    created_by: Optional[Any]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostTemplates(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    blocks: Optional[Any]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutTemplatesId(BaseModel):
    id: Optional[Any]=None
    name: Optional[str]=None
    description: Optional[str]=None
    workspace_id: Optional[Any]=None
    created_by: Optional[Any]=None
    blocks: Optional[Any]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostDatabases(BaseModel):
    name: Optional[str]=None
    view_type: Optional[str]=None
    properties: Optional[Any]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetWorkspaceMembersIdQueryParams(BaseModel):
    """Query parameter validation for get_workspace_members_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTemplatesIdQueryParams(BaseModel):
    """Query parameter validation for get_templates_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetBlocksIdQueryParams(BaseModel):
    """Query parameter validation for get_blocks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBlocksIdQueryParams(BaseModel):
    """Query parameter validation for delete_blocks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPagesIdQueryParams(BaseModel):
    """Query parameter validation for get_pages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePagesIdQueryParams(BaseModel):
    """Query parameter validation for delete_pages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteWorkspaceMembersIdQueryParams(BaseModel):
    """Query parameter validation for delete_workspace_members_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteWorkspacesIdQueryParams(BaseModel):
    """Query parameter validation for delete_workspaces_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetDatabasesIdQueryParams(BaseModel):
    """Query parameter validation for get_databases_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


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


class GetDatabaseItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_database_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTemplatesIdQueryParams(BaseModel):
    """Query parameter validation for delete_templates_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDatabaseItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_database_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDatabasesIdQueryParams(BaseModel):
    """Query parameter validation for delete_databases_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetWorkspacesIdQueryParams(BaseModel):
    """Query parameter validation for get_workspaces_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
