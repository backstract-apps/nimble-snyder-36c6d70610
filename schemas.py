from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    niche: Optional[str]=None
    reputation_score: Optional[float]=None


class ReadProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    niche: Optional[str]=None
    reputation_score: Optional[float]=None
    class Config:
        from_attributes = True


class Deals(BaseModel):
    owner_id: Optional[Union[int, float]]=None
    brand_name: Optional[str]=None
    platform: Optional[str]=None
    budget: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadDeals(BaseModel):
    owner_id: Optional[Union[int, float]]=None
    brand_name: Optional[str]=None
    platform: Optional[str]=None
    budget: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class TradeOffers(BaseModel):
    deal_id: Optional[Union[int, float]]=None
    sender_id: Optional[Union[int, float]]=None
    offer_type: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadTradeOffers(BaseModel):
    deal_id: Optional[Union[int, float]]=None
    sender_id: Optional[Union[int, float]]=None
    offer_type: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Messages(BaseModel):
    trade_offer_id: Optional[Union[int, float]]=None
    sender_id: Optional[Union[int, float]]=None
    content: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadMessages(BaseModel):
    trade_offer_id: Optional[Union[int, float]]=None
    sender_id: Optional[Union[int, float]]=None
    content: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostTradeOffers(BaseModel):
    deal_id: Optional[Union[int, float]]=None
    sender_id: Optional[Union[int, float]]=None
    offer_type: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTradeOffersId(BaseModel):
    id: Union[int, float] = Field(...)
    deal_id: Optional[Union[int, float]]=None
    sender_id: Optional[Union[int, float]]=None
    offer_type: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMessages(BaseModel):
    trade_offer_id: Optional[Union[int, float]]=None
    sender_id: Optional[Union[int, float]]=None
    content: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMessagesId(BaseModel):
    id: Union[int, float] = Field(...)
    trade_offer_id: Optional[Union[int, float]]=None
    sender_id: Optional[Union[int, float]]=None
    content: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    niche: Optional[str]=None
    reputation_score: Optional[Any]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    niche: Optional[str]=None
    reputation_score: Optional[Any]=None

    class Config:
        from_attributes = True



class PostDeals(BaseModel):
    owner_id: Optional[Union[int, float]]=None
    brand_name: Optional[str]=None
    platform: Optional[str]=None
    budget: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutDealsId(BaseModel):
    id: Union[int, float] = Field(...)
    owner_id: Optional[Union[int, float]]=None
    brand_name: Optional[str]=None
    platform: Optional[str]=None
    budget: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetTradeOffersIdQueryParams(BaseModel):
    """Query parameter validation for get_trade_offers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTradeOffersIdQueryParams(BaseModel):
    """Query parameter validation for delete_trade_offers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMessagesIdQueryParams(BaseModel):
    """Query parameter validation for get_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMessagesIdQueryParams(BaseModel):
    """Query parameter validation for delete_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetDealsIdQueryParams(BaseModel):
    """Query parameter validation for get_deals_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDealsIdQueryParams(BaseModel):
    """Query parameter validation for delete_deals_id"""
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
