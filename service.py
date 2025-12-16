from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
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
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    location_lat: float = raw_data.location_lat
    location_lon: float = raw_data.location_lon
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "location_lat": location_lat,
            "location_lon": location_lon,
            "created_at_dt": created_at_dt,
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


async def get_user_interests(db: Session):

    query = db.query(models.UserInterests)

    user_interests_all = query.all()
    user_interests_all = (
        [new_data.to_dict() for new_data in user_interests_all]
        if user_interests_all
        else user_interests_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_interests_all": user_interests_all},
    }
    return res


async def get_photos_id(db: Session, id: int):

    query = db.query(models.Photos)
    query = query.filter(and_(models.Photos.id == id))

    photos_one = query.first()

    photos_one = (
        (photos_one.to_dict() if hasattr(photos_one, "to_dict") else vars(photos_one))
        if photos_one
        else photos_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"photos_one": photos_one},
    }
    return res


async def get_messages(db: Session):

    query = db.query(models.Messages)

    messages_all = query.all()
    messages_all = (
        [new_data.to_dict() for new_data in messages_all]
        if messages_all
        else messages_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"messages_all": messages_all},
    }
    return res


async def get_users(db: Session):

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


async def get_photos(db: Session):

    query = db.query(models.Photos)

    photos_all = query.all()
    photos_all = (
        [new_data.to_dict() for new_data in photos_all] if photos_all else photos_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"photos_all": photos_all},
    }
    return res


async def get_interactions(db: Session):

    query = db.query(models.Interactions)

    interactions_all = query.all()
    interactions_all = (
        [new_data.to_dict() for new_data in interactions_all]
        if interactions_all
        else interactions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interactions_all": interactions_all},
    }
    return res


async def get_user_interests_user_id(db: Session, user_id: int):

    query = db.query(models.UserInterests)
    query = query.filter(and_(models.UserInterests.user_id == user_id))

    user_interests_one = query.first()

    user_interests_one = (
        (
            user_interests_one.to_dict()
            if hasattr(user_interests_one, "to_dict")
            else vars(user_interests_one)
        )
        if user_interests_one
        else user_interests_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_interests_one": user_interests_one},
    }
    return res


async def get_interactions_id(db: Session, id: int):

    query = db.query(models.Interactions)
    query = query.filter(and_(models.Interactions.id == id))

    interactions_one = query.first()

    interactions_one = (
        (
            interactions_one.to_dict()
            if hasattr(interactions_one, "to_dict")
            else vars(interactions_one)
        )
        if interactions_one
        else interactions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interactions_one": interactions_one},
    }
    return res


async def get_users_id(db: Session, id: int):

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


async def get_messages_id(db: Session, id: int):

    query = db.query(models.Messages)
    query = query.filter(and_(models.Messages.id == id))

    messages_one = query.first()

    messages_one = (
        (
            messages_one.to_dict()
            if hasattr(messages_one, "to_dict")
            else vars(messages_one)
        )
        if messages_one
        else messages_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"messages_one": messages_one},
    }
    return res


async def post_user_interests(db: Session, raw_data: schemas.PostUserInterests):
    user_id: int = raw_data.user_id
    interest_tag: str = raw_data.interest_tag
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "interest_tag": interest_tag,
        "created_at_dt": created_at_dt,
    }
    new_user_interests = models.UserInterests(**record_to_be_added)
    db.add(new_user_interests)
    db.commit()
    db.refresh(new_user_interests)
    user_interests_inserted_record = new_user_interests.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_interests_inserted_record": user_interests_inserted_record},
    }
    return res


async def post_interactions(db: Session, raw_data: schemas.PostInteractions):
    swiper_id: int = raw_data.swiper_id
    swiped_id: int = raw_data.swiped_id
    action_type: str = raw_data.action_type
    is_mutual_match: int = raw_data.is_mutual_match
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "swiped_id": swiped_id,
        "swiper_id": swiper_id,
        "action_type": action_type,
        "created_at_dt": created_at_dt,
        "is_mutual_match": is_mutual_match,
    }
    new_interactions = models.Interactions(**record_to_be_added)
    db.add(new_interactions)
    db.commit()
    db.refresh(new_interactions)
    interactions_inserted_record = new_interactions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interactions_inserted_record": interactions_inserted_record},
    }
    return res


async def post_photos(db: Session, raw_data: schemas.PostPhotos):
    user_id: int = raw_data.user_id
    url: str = raw_data.url
    display_order: int = raw_data.display_order
    is_verified_photo: int = raw_data.is_verified_photo
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "url": url,
        "user_id": user_id,
        "created_at_dt": created_at_dt,
        "display_order": display_order,
        "is_verified_photo": is_verified_photo,
    }
    new_photos = models.Photos(**record_to_be_added)
    db.add(new_photos)
    db.commit()
    db.refresh(new_photos)
    photos_inserted_record = new_photos.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"photos_inserted_record": photos_inserted_record},
    }
    return res


async def post_messages(db: Session, raw_data: schemas.PostMessages):
    interaction_id: int = raw_data.interaction_id
    sender_id: int = raw_data.sender_id
    content: str = raw_data.content
    is_read: int = raw_data.is_read
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "content": content,
        "is_read": is_read,
        "sender_id": sender_id,
        "created_at_dt": created_at_dt,
        "interaction_id": interaction_id,
    }
    new_messages = models.Messages(**record_to_be_added)
    db.add(new_messages)
    db.commit()
    db.refresh(new_messages)
    messages_inserted_record = new_messages.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"messages_inserted_record": messages_inserted_record},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    location_lat: float = raw_data.location_lat
    location_lon: float = raw_data.location_lon
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "location_lat": location_lat,
        "location_lon": location_lon,
        "created_at_dt": created_at_dt,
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


async def put_user_interests_user_id(
    db: Session, raw_data: schemas.PutUserInterestsUserId
):
    user_id: int = raw_data.user_id
    interest_tag: str = raw_data.interest_tag
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.UserInterests)
    query = query.filter(and_(models.UserInterests.user_id == user_id))
    user_interests_edited_record = query.first()

    if user_interests_edited_record:
        for key, value in {
            "user_id": user_id,
            "interest_tag": interest_tag,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(user_interests_edited_record, key, value)

        db.commit()
        db.refresh(user_interests_edited_record)

        user_interests_edited_record = (
            user_interests_edited_record.to_dict()
            if hasattr(user_interests_edited_record, "to_dict")
            else vars(user_interests_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_interests_edited_record": user_interests_edited_record},
    }
    return res


async def put_interactions_id(db: Session, raw_data: schemas.PutInteractionsId):
    id: int = raw_data.id
    swiper_id: int = raw_data.swiper_id
    swiped_id: int = raw_data.swiped_id
    action_type: str = raw_data.action_type
    is_mutual_match: int = raw_data.is_mutual_match
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Interactions)
    query = query.filter(and_(models.Interactions.id == id))
    interactions_edited_record = query.first()

    if interactions_edited_record:
        for key, value in {
            "id": id,
            "swiped_id": swiped_id,
            "swiper_id": swiper_id,
            "action_type": action_type,
            "created_at_dt": created_at_dt,
            "is_mutual_match": is_mutual_match,
        }.items():
            setattr(interactions_edited_record, key, value)

        db.commit()
        db.refresh(interactions_edited_record)

        interactions_edited_record = (
            interactions_edited_record.to_dict()
            if hasattr(interactions_edited_record, "to_dict")
            else vars(interactions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interactions_edited_record": interactions_edited_record},
    }
    return res


async def put_messages_id(db: Session, raw_data: schemas.PutMessagesId):
    id: int = raw_data.id
    interaction_id: int = raw_data.interaction_id
    sender_id: int = raw_data.sender_id
    content: str = raw_data.content
    is_read: int = raw_data.is_read
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Messages)
    query = query.filter(and_(models.Messages.id == id))
    messages_edited_record = query.first()

    if messages_edited_record:
        for key, value in {
            "id": id,
            "content": content,
            "is_read": is_read,
            "sender_id": sender_id,
            "created_at_dt": created_at_dt,
            "interaction_id": interaction_id,
        }.items():
            setattr(messages_edited_record, key, value)

        db.commit()
        db.refresh(messages_edited_record)

        messages_edited_record = (
            messages_edited_record.to_dict()
            if hasattr(messages_edited_record, "to_dict")
            else vars(messages_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"messages_edited_record": messages_edited_record},
    }
    return res


async def put_photos_id(db: Session, raw_data: schemas.PutPhotosId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    url: str = raw_data.url
    display_order: int = raw_data.display_order
    is_verified_photo: int = raw_data.is_verified_photo
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Photos)
    query = query.filter(and_(models.Photos.id == id))
    photos_edited_record = query.first()

    if photos_edited_record:
        for key, value in {
            "id": id,
            "url": url,
            "user_id": user_id,
            "created_at_dt": created_at_dt,
            "display_order": display_order,
            "is_verified_photo": is_verified_photo,
        }.items():
            setattr(photos_edited_record, key, value)

        db.commit()
        db.refresh(photos_edited_record)

        photos_edited_record = (
            photos_edited_record.to_dict()
            if hasattr(photos_edited_record, "to_dict")
            else vars(photos_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"photos_edited_record": photos_edited_record},
    }
    return res


async def delete_interactions_id(db: Session, id: int):

    query = db.query(models.Interactions)
    query = query.filter(and_(models.Interactions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        interactions_deleted = record_to_delete.to_dict()
    else:
        interactions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interactions_deleted": interactions_deleted},
    }
    return res


async def delete_messages_id(db: Session, id: int):

    query = db.query(models.Messages)
    query = query.filter(and_(models.Messages.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        messages_deleted = record_to_delete.to_dict()
    else:
        messages_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"messages_deleted": messages_deleted},
    }
    return res


async def delete_user_interests_user_id(db: Session, user_id: int):

    query = db.query(models.UserInterests)
    query = query.filter(and_(models.UserInterests.user_id == user_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_interests_deleted = record_to_delete.to_dict()
    else:
        user_interests_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_interests_deleted": user_interests_deleted},
    }
    return res


async def delete_photos_id(db: Session, id: int):

    query = db.query(models.Photos)
    query = query.filter(and_(models.Photos.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        photos_deleted = record_to_delete.to_dict()
    else:
        photos_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"photos_deleted": photos_deleted},
    }
    return res


async def delete_users_id(db: Session, id: int):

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
