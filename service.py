from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_blocks(request: Request, db: Session):

    query = db.query(models.Blocks)

    blocks_all = query.all()
    blocks_all = (
        [new_data.to_dict() for new_data in blocks_all] if blocks_all else blocks_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"blocks_all": blocks_all},
    }
    return res


async def get_workspace_members(request: Request, db: Session):

    query = db.query(models.WorkspaceMembers)

    workspace_members_all = query.all()
    workspace_members_all = (
        [new_data.to_dict() for new_data in workspace_members_all]
        if workspace_members_all
        else workspace_members_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"workspace_members_all": workspace_members_all},
    }
    return res


async def get_workspace_members_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.WorkspaceMembers)
    query = query.filter(and_(models.WorkspaceMembers.id == id))

    workspace_members_one = query.first()

    workspace_members_one = (
        (
            workspace_members_one.to_dict()
            if hasattr(workspace_members_one, "to_dict")
            else vars(workspace_members_one)
        )
        if workspace_members_one
        else workspace_members_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"workspace_members_one": workspace_members_one},
    }
    return res


async def get_pages(request: Request, db: Session):

    query = db.query(models.Pages)

    pages_all = query.all()
    pages_all = (
        [new_data.to_dict() for new_data in pages_all] if pages_all else pages_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"pages_all": pages_all},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_templates_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Templates)
    query = query.filter(and_(models.Templates.id == id))

    templates_one = query.first()

    templates_one = (
        (
            templates_one.to_dict()
            if hasattr(templates_one, "to_dict")
            else vars(templates_one)
        )
        if templates_one
        else templates_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"templates_one": templates_one},
    }
    return res


async def get_blocks_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Blocks)
    query = query.filter(and_(models.Blocks.id == id))

    blocks_one = query.first()

    blocks_one = (
        (blocks_one.to_dict() if hasattr(blocks_one, "to_dict") else vars(blocks_one))
        if blocks_one
        else blocks_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"blocks_one": blocks_one},
    }
    return res


async def post_blocks(
    request: Request,
    db: Session,
    raw_data: schemas.PostBlocks,
):
    type: str = raw_data.type
    content: str = raw_data.content
    properties: dict = raw_data.properties
    order: Union[int, float] = raw_data.order
    parent_id: uuid.UUID = raw_data.parent_id
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at

    record_to_be_added = {
        "type": type,
        "order": order,
        "content": content,
        "parent_id": parent_id,
        "created_at": created_at,
        "properties": properties,
        "updated_at": updated_at,
    }
    new_blocks = models.Blocks(**record_to_be_added)
    db.add(new_blocks)
    db.commit()
    db.refresh(new_blocks)
    blocks_inserted_record = new_blocks.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"blocks_inserted_record": blocks_inserted_record},
    }
    return res


async def put_blocks_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutBlocksId,
):
    id: uuid.UUID = raw_data.id
    page_id: uuid.UUID = raw_data.page_id
    type: str = raw_data.type
    content: str = raw_data.content
    properties: dict = raw_data.properties
    order: Union[int, float] = raw_data.order
    parent_id: uuid.UUID = raw_data.parent_id
    created_by: uuid.UUID = raw_data.created_by
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at

    query = db.query(models.Blocks)
    query = query.filter(and_(models.Blocks.id == id))
    blocks_edited_record = query.first()

    if blocks_edited_record:
        for key, value in {
            "id": id,
            "type": type,
            "order": order,
            "content": content,
            "page_id": page_id,
            "parent_id": parent_id,
            "created_at": created_at,
            "created_by": created_by,
            "properties": properties,
            "updated_at": updated_at,
        }.items():
            setattr(blocks_edited_record, key, value)

        db.commit()

        db.refresh(blocks_edited_record)

        blocks_edited_record = (
            blocks_edited_record.to_dict()
            if hasattr(blocks_edited_record, "to_dict")
            else vars(blocks_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"blocks_edited_record": blocks_edited_record},
    }
    return res


async def delete_blocks_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Blocks)
    query = query.filter(and_(models.Blocks.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        blocks_deleted = record_to_delete.to_dict()
    else:
        blocks_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"blocks_deleted": blocks_deleted},
    }
    return res


async def get_pages_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Pages)
    query = query.filter(and_(models.Pages.id == id))

    pages_one = query.first()

    pages_one = (
        (pages_one.to_dict() if hasattr(pages_one, "to_dict") else vars(pages_one))
        if pages_one
        else pages_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"pages_one": pages_one},
    }
    return res


async def post_pages(
    request: Request,
    db: Session,
    raw_data: schemas.PostPages,
):
    title: str = raw_data.title
    parent_id: uuid.UUID = raw_data.parent_id
    is_public: bool = raw_data.is_public
    cover_image: str = raw_data.cover_image
    icon: str = raw_data.icon
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at

    record_to_be_added = {
        "icon": icon,
        "title": title,
        "is_public": is_public,
        "parent_id": parent_id,
        "created_at": created_at,
        "updated_at": updated_at,
        "cover_image": cover_image,
    }
    new_pages = models.Pages(**record_to_be_added)
    db.add(new_pages)
    db.commit()
    db.refresh(new_pages)
    pages_inserted_record = new_pages.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"pages_inserted_record": pages_inserted_record},
    }
    return res


async def put_pages_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPagesId,
):
    id: uuid.UUID = raw_data.id
    title: str = raw_data.title
    workspace_id: uuid.UUID = raw_data.workspace_id
    parent_id: uuid.UUID = raw_data.parent_id
    created_by: uuid.UUID = raw_data.created_by
    is_public: bool = raw_data.is_public
    cover_image: str = raw_data.cover_image
    icon: str = raw_data.icon
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at

    query = db.query(models.Pages)
    query = query.filter(and_(models.Pages.id == id))
    pages_edited_record = query.first()

    if pages_edited_record:
        for key, value in {
            "id": id,
            "icon": icon,
            "title": title,
            "is_public": is_public,
            "parent_id": parent_id,
            "created_at": created_at,
            "created_by": created_by,
            "updated_at": updated_at,
            "cover_image": cover_image,
            "workspace_id": workspace_id,
        }.items():
            setattr(pages_edited_record, key, value)

        db.commit()

        db.refresh(pages_edited_record)

        pages_edited_record = (
            pages_edited_record.to_dict()
            if hasattr(pages_edited_record, "to_dict")
            else vars(pages_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"pages_edited_record": pages_edited_record},
    }
    return res


async def delete_pages_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Pages)
    query = query.filter(and_(models.Pages.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        pages_deleted = record_to_delete.to_dict()
    else:
        pages_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"pages_deleted": pages_deleted},
    }
    return res


async def post_workspace_members(
    request: Request,
    db: Session,
    raw_data: schemas.PostWorkspaceMembers,
):
    role: str = raw_data.role
    joined_at: datetime.datetime = raw_data.joined_at

    record_to_be_added = {"role": role, "joined_at": joined_at}
    new_workspace_members = models.WorkspaceMembers(**record_to_be_added)
    db.add(new_workspace_members)
    db.commit()
    db.refresh(new_workspace_members)
    workspace_members_inserted_record = new_workspace_members.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "workspace_members_inserted_record": workspace_members_inserted_record
        },
    }
    return res


async def put_workspace_members_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutWorkspaceMembersId,
):
    id: uuid.UUID = raw_data.id
    workspace_id: uuid.UUID = raw_data.workspace_id
    user_id: uuid.UUID = raw_data.user_id
    role: str = raw_data.role
    joined_at: datetime.datetime = raw_data.joined_at

    query = db.query(models.WorkspaceMembers)
    query = query.filter(and_(models.WorkspaceMembers.id == id))
    workspace_members_edited_record = query.first()

    if workspace_members_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "user_id": user_id,
            "joined_at": joined_at,
            "workspace_id": workspace_id,
        }.items():
            setattr(workspace_members_edited_record, key, value)

        db.commit()

        db.refresh(workspace_members_edited_record)

        workspace_members_edited_record = (
            workspace_members_edited_record.to_dict()
            if hasattr(workspace_members_edited_record, "to_dict")
            else vars(workspace_members_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"workspace_members_edited_record": workspace_members_edited_record},
    }
    return res


async def put_workspaces_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutWorkspacesId,
):
    id: uuid.UUID = raw_data.id
    name: str = raw_data.name
    description: str = raw_data.description
    owner_id: uuid.UUID = raw_data.owner_id
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at

    query = db.query(models.Workspaces)
    query = query.filter(and_(models.Workspaces.id == id))
    workspaces_edited_record = query.first()

    if workspaces_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "owner_id": owner_id,
            "created_at": created_at,
            "updated_at": updated_at,
            "description": description,
        }.items():
            setattr(workspaces_edited_record, key, value)

        db.commit()

        db.refresh(workspaces_edited_record)

        workspaces_edited_record = (
            workspaces_edited_record.to_dict()
            if hasattr(workspaces_edited_record, "to_dict")
            else vars(workspaces_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"workspaces_edited_record": workspaces_edited_record},
    }
    return res


async def delete_workspace_members_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.WorkspaceMembers)
    query = query.filter(and_(models.WorkspaceMembers.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        workspace_members_deleted = record_to_delete.to_dict()
    else:
        workspace_members_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"workspace_members_deleted": workspace_members_deleted},
    }
    return res


async def post_workspaces(
    request: Request,
    db: Session,
    raw_data: schemas.PostWorkspaces,
):
    name: str = raw_data.name
    description: str = raw_data.description
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at

    record_to_be_added = {
        "name": name,
        "created_at": created_at,
        "updated_at": updated_at,
        "description": description,
    }
    new_workspaces = models.Workspaces(**record_to_be_added)
    db.add(new_workspaces)
    db.commit()
    db.refresh(new_workspaces)
    workspaces_inserted_record = new_workspaces.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"workspaces_inserted_record": workspaces_inserted_record},
    }
    return res


async def delete_workspaces_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Workspaces)
    query = query.filter(and_(models.Workspaces.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        workspaces_deleted = record_to_delete.to_dict()
    else:
        workspaces_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"workspaces_deleted": workspaces_deleted},
    }
    return res


async def get_databases_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Databases)
    query = query.filter(and_(models.Databases.id == id))

    databases_one = query.first()

    databases_one = (
        (
            databases_one.to_dict()
            if hasattr(databases_one, "to_dict")
            else vars(databases_one)
        )
        if databases_one
        else databases_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"databases_one": databases_one},
    }
    return res


async def put_databases_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutDatabasesId,
):
    id: uuid.UUID = raw_data.id
    page_id: uuid.UUID = raw_data.page_id
    name: str = raw_data.name
    view_type: str = raw_data.view_type
    properties: dict = raw_data.properties
    created_by: uuid.UUID = raw_data.created_by
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at

    query = db.query(models.Databases)
    query = query.filter(and_(models.Databases.id == id))
    databases_edited_record = query.first()

    if databases_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "page_id": page_id,
            "view_type": view_type,
            "created_at": created_at,
            "created_by": created_by,
            "properties": properties,
            "updated_at": updated_at,
        }.items():
            setattr(databases_edited_record, key, value)

        db.commit()

        db.refresh(databases_edited_record)

        databases_edited_record = (
            databases_edited_record.to_dict()
            if hasattr(databases_edited_record, "to_dict")
            else vars(databases_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"databases_edited_record": databases_edited_record},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    name: str = raw_data.name
    avatar_url: str = raw_data.avatar_url
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at

    record_to_be_added = {
        "name": name,
        "email": email,
        "avatar_url": avatar_url,
        "created_at": created_at,
        "updated_at": updated_at,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: uuid.UUID = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    name: str = raw_data.name
    avatar_url: str = raw_data.avatar_url
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "email": email,
            "avatar_url": avatar_url,
            "created_at": created_at,
            "updated_at": updated_at,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_database_items_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.DatabaseItems)
    query = query.filter(and_(models.DatabaseItems.id == id))

    database_items_one = query.first()

    database_items_one = (
        (
            database_items_one.to_dict()
            if hasattr(database_items_one, "to_dict")
            else vars(database_items_one)
        )
        if database_items_one
        else database_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"database_items_one": database_items_one},
    }
    return res


async def post_database_items(
    request: Request,
    db: Session,
    raw_data: schemas.PostDatabaseItems,
):
    properties: dict = raw_data.properties
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at

    record_to_be_added = {
        "created_at": created_at,
        "properties": properties,
        "updated_at": updated_at,
    }
    new_database_items = models.DatabaseItems(**record_to_be_added)
    db.add(new_database_items)
    db.commit()
    db.refresh(new_database_items)
    database_items_inserted_record = new_database_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"database_items_inserted_record": database_items_inserted_record},
    }
    return res


async def put_database_items_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutDatabaseItemsId,
):
    id: uuid.UUID = raw_data.id
    database_id: uuid.UUID = raw_data.database_id
    properties: dict = raw_data.properties
    created_by: uuid.UUID = raw_data.created_by
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at

    query = db.query(models.DatabaseItems)
    query = query.filter(and_(models.DatabaseItems.id == id))
    database_items_edited_record = query.first()

    if database_items_edited_record:
        for key, value in {
            "id": id,
            "created_at": created_at,
            "created_by": created_by,
            "properties": properties,
            "updated_at": updated_at,
            "database_id": database_id,
        }.items():
            setattr(database_items_edited_record, key, value)

        db.commit()

        db.refresh(database_items_edited_record)

        database_items_edited_record = (
            database_items_edited_record.to_dict()
            if hasattr(database_items_edited_record, "to_dict")
            else vars(database_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"database_items_edited_record": database_items_edited_record},
    }
    return res


async def post_templates(
    request: Request,
    db: Session,
    raw_data: schemas.PostTemplates,
):
    name: str = raw_data.name
    description: str = raw_data.description
    blocks: dict = raw_data.blocks
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at

    record_to_be_added = {
        "name": name,
        "blocks": blocks,
        "created_at": created_at,
        "updated_at": updated_at,
        "description": description,
    }
    new_templates = models.Templates(**record_to_be_added)
    db.add(new_templates)
    db.commit()
    db.refresh(new_templates)
    templates_inserted_record = new_templates.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"templates_inserted_record": templates_inserted_record},
    }
    return res


async def put_templates_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTemplatesId,
):
    id: uuid.UUID = raw_data.id
    name: str = raw_data.name
    description: str = raw_data.description
    workspace_id: uuid.UUID = raw_data.workspace_id
    created_by: uuid.UUID = raw_data.created_by
    blocks: dict = raw_data.blocks
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at

    query = db.query(models.Templates)
    query = query.filter(and_(models.Templates.id == id))
    templates_edited_record = query.first()

    if templates_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "blocks": blocks,
            "created_at": created_at,
            "created_by": created_by,
            "updated_at": updated_at,
            "description": description,
            "workspace_id": workspace_id,
        }.items():
            setattr(templates_edited_record, key, value)

        db.commit()

        db.refresh(templates_edited_record)

        templates_edited_record = (
            templates_edited_record.to_dict()
            if hasattr(templates_edited_record, "to_dict")
            else vars(templates_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"templates_edited_record": templates_edited_record},
    }
    return res


async def delete_templates_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Templates)
    query = query.filter(and_(models.Templates.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        templates_deleted = record_to_delete.to_dict()
    else:
        templates_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"templates_deleted": templates_deleted},
    }
    return res


async def get_database_items(request: Request, db: Session):

    query = db.query(models.DatabaseItems)

    database_items_all = query.all()
    database_items_all = (
        [new_data.to_dict() for new_data in database_items_all]
        if database_items_all
        else database_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"database_items_all": database_items_all},
    }
    return res


async def delete_database_items_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.DatabaseItems)
    query = query.filter(and_(models.DatabaseItems.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        database_items_deleted = record_to_delete.to_dict()
    else:
        database_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"database_items_deleted": database_items_deleted},
    }
    return res


async def get_workspaces(request: Request, db: Session):

    query = db.query(models.Workspaces)

    workspaces_all = query.all()
    workspaces_all = (
        [new_data.to_dict() for new_data in workspaces_all]
        if workspaces_all
        else workspaces_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"workspaces_all": workspaces_all},
    }
    return res


async def delete_databases_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Databases)
    query = query.filter(and_(models.Databases.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        databases_deleted = record_to_delete.to_dict()
    else:
        databases_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"databases_deleted": databases_deleted},
    }
    return res


async def post_databases(
    request: Request,
    db: Session,
    raw_data: schemas.PostDatabases,
):
    name: str = raw_data.name
    view_type: str = raw_data.view_type
    properties: dict = raw_data.properties
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at

    record_to_be_added = {
        "name": name,
        "view_type": view_type,
        "created_at": created_at,
        "properties": properties,
        "updated_at": updated_at,
    }
    new_databases = models.Databases(**record_to_be_added)
    db.add(new_databases)
    db.commit()
    db.refresh(new_databases)
    databases_inserted_record = new_databases.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"databases_inserted_record": databases_inserted_record},
    }
    return res


async def get_templates(request: Request, db: Session):

    query = db.query(models.Templates)

    templates_all = query.all()
    templates_all = (
        [new_data.to_dict() for new_data in templates_all]
        if templates_all
        else templates_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"templates_all": templates_all},
    }
    return res


async def get_databases(request: Request, db: Session):

    query = db.query(models.Databases)

    databases_all = query.all()
    databases_all = (
        [new_data.to_dict() for new_data in databases_all]
        if databases_all
        else databases_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"databases_all": databases_all},
    }
    return res


async def get_workspaces_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Workspaces)
    query = query.filter(and_(models.Workspaces.id == id))

    workspaces_one = query.first()

    workspaces_one = (
        (
            workspaces_one.to_dict()
            if hasattr(workspaces_one, "to_dict")
            else vars(workspaces_one)
        )
        if workspaces_one
        else workspaces_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"workspaces_one": workspaces_one},
    }
    return res
