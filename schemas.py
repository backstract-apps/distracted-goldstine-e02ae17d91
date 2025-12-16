from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    location_lat: Optional[float]=None
    location_lon: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    location_lat: Optional[float]=None
    location_lon: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Photos(BaseModel):
    user_id: Optional[int]=None
    url: Optional[str]=None
    display_order: Optional[int]=None
    is_verified_photo: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadPhotos(BaseModel):
    user_id: Optional[int]=None
    url: Optional[str]=None
    display_order: Optional[int]=None
    is_verified_photo: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Interactions(BaseModel):
    swiper_id: Optional[int]=None
    swiped_id: Optional[int]=None
    action_type: Optional[str]=None
    is_mutual_match: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadInteractions(BaseModel):
    swiper_id: Optional[int]=None
    swiped_id: Optional[int]=None
    action_type: Optional[str]=None
    is_mutual_match: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Messages(BaseModel):
    interaction_id: Optional[int]=None
    sender_id: Optional[int]=None
    content: Optional[str]=None
    is_read: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadMessages(BaseModel):
    interaction_id: Optional[int]=None
    sender_id: Optional[int]=None
    content: Optional[str]=None
    is_read: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserInterests(BaseModel):
    user_id: int
    interest_tag: str
    created_at_dt: Optional[Any]=None


class ReadUserInterests(BaseModel):
    user_id: int
    interest_tag: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    location_lat: Optional[Any]=None
    location_lon: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserInterests(BaseModel):
    user_id: int = Field(...)
    interest_tag: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostInteractions(BaseModel):
    swiper_id: Optional[int]=None
    swiped_id: Optional[int]=None
    action_type: Optional[str]=None
    is_mutual_match: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPhotos(BaseModel):
    user_id: Optional[int]=None
    url: Optional[str]=None
    display_order: Optional[int]=None
    is_verified_photo: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMessages(BaseModel):
    interaction_id: Optional[int]=None
    sender_id: Optional[int]=None
    content: Optional[str]=None
    is_read: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    location_lat: Optional[Any]=None
    location_lon: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserInterestsUserId(BaseModel):
    user_id: int = Field(...)
    interest_tag: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutInteractionsId(BaseModel):
    id: int = Field(...)
    swiper_id: Optional[int]=None
    swiped_id: Optional[int]=None
    action_type: Optional[str]=None
    is_mutual_match: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMessagesId(BaseModel):
    id: int = Field(...)
    interaction_id: Optional[int]=None
    sender_id: Optional[int]=None
    content: Optional[str]=None
    is_read: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPhotosId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    url: Optional[str]=None
    display_order: Optional[int]=None
    is_verified_photo: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetPhotosIdQueryParams(BaseModel):
    """Query parameter validation for get_photos_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserInterestsUserIdQueryParams(BaseModel):
    """Query parameter validation for get_user_interests_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class GetInteractionsIdQueryParams(BaseModel):
    """Query parameter validation for get_interactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMessagesIdQueryParams(BaseModel):
    """Query parameter validation for get_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteInteractionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_interactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMessagesIdQueryParams(BaseModel):
    """Query parameter validation for delete_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserInterestsUserIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_interests_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class DeletePhotosIdQueryParams(BaseModel):
    """Query parameter validation for delete_photos_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
