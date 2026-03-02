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


async def get_profiles(request: Request, db: Session):

    query = db.query(models.Profiles)

    profiles_all = query.all()
    profiles_all = (
        [new_data.to_dict() for new_data in profiles_all]
        if profiles_all
        else profiles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_all": profiles_all},
    }
    return res


async def get_trade_offers(request: Request, db: Session):

    query = db.query(models.TradeOffers)

    trade_offers_all = query.all()
    trade_offers_all = (
        [new_data.to_dict() for new_data in trade_offers_all]
        if trade_offers_all
        else trade_offers_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trade_offers_all": trade_offers_all},
    }
    return res


async def get_trade_offers_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.TradeOffers)
    query = query.filter(and_(models.TradeOffers.id == id))

    trade_offers_one = query.first()

    trade_offers_one = (
        (
            trade_offers_one.to_dict()
            if hasattr(trade_offers_one, "to_dict")
            else vars(trade_offers_one)
        )
        if trade_offers_one
        else trade_offers_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trade_offers_one": trade_offers_one},
    }
    return res


async def post_trade_offers(
    request: Request,
    db: Session,
    raw_data: schemas.PostTradeOffers,
):
    deal_id: Union[int, float] = raw_data.deal_id
    sender_id: Union[int, float] = raw_data.sender_id
    offer_type: str = raw_data.offer_type
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "status": status,
        "deal_id": deal_id,
        "sender_id": sender_id,
        "offer_type": offer_type,
        "created_at_dt": created_at_dt,
    }
    new_trade_offers = models.TradeOffers(**record_to_be_added)
    db.add(new_trade_offers)
    db.commit()
    # db.refresh(new_trade_offers)
    trade_offers_inserted_record = new_trade_offers.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trade_offers_inserted_record": trade_offers_inserted_record},
    }
    return res


async def put_trade_offers_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTradeOffersId,
):
    id: Union[int, float] = raw_data.id
    deal_id: Union[int, float] = raw_data.deal_id
    sender_id: Union[int, float] = raw_data.sender_id
    offer_type: str = raw_data.offer_type
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.TradeOffers)
    query = query.filter(and_(models.TradeOffers.id == id))
    trade_offers_edited_record = query.first()

    if trade_offers_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "deal_id": deal_id,
            "sender_id": sender_id,
            "offer_type": offer_type,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(trade_offers_edited_record, key, value)

        db.commit()

        # db.refresh(trade_offers_edited_record)

        trade_offers_edited_record = (
            trade_offers_edited_record.to_dict()
            if hasattr(trade_offers_edited_record, "to_dict")
            else vars(trade_offers_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trade_offers_edited_record": trade_offers_edited_record},
    }
    return res


async def delete_trade_offers_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.TradeOffers)
    query = query.filter(and_(models.TradeOffers.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        trade_offers_deleted = record_to_delete.to_dict()
    else:
        trade_offers_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trade_offers_deleted": trade_offers_deleted},
    }
    return res


async def get_messages(request: Request, db: Session):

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


async def get_messages_id(request: Request, db: Session, id: Union[int, float]):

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


async def post_messages(
    request: Request,
    db: Session,
    raw_data: schemas.PostMessages,
):
    trade_offer_id: Union[int, float] = raw_data.trade_offer_id
    sender_id: Union[int, float] = raw_data.sender_id
    content: str = raw_data.content
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "content": content,
        "sender_id": sender_id,
        "created_at_dt": created_at_dt,
        "trade_offer_id": trade_offer_id,
    }
    new_messages = models.Messages(**record_to_be_added)
    db.add(new_messages)
    db.commit()
    # db.refresh(new_messages)
    messages_inserted_record = new_messages.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"messages_inserted_record": messages_inserted_record},
    }
    return res


async def put_messages_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutMessagesId,
):
    id: Union[int, float] = raw_data.id
    trade_offer_id: Union[int, float] = raw_data.trade_offer_id
    sender_id: Union[int, float] = raw_data.sender_id
    content: str = raw_data.content
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Messages)
    query = query.filter(and_(models.Messages.id == id))
    messages_edited_record = query.first()

    if messages_edited_record:
        for key, value in {
            "id": id,
            "content": content,
            "sender_id": sender_id,
            "created_at_dt": created_at_dt,
            "trade_offer_id": trade_offer_id,
        }.items():
            setattr(messages_edited_record, key, value)

        db.commit()

        # db.refresh(messages_edited_record)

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


async def delete_messages_id(request: Request, db: Session, id: Union[int, float]):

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


async def get_profiles_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))

    profiles_one = query.first()

    profiles_one = (
        (
            profiles_one.to_dict()
            if hasattr(profiles_one, "to_dict")
            else vars(profiles_one)
        )
        if profiles_one
        else profiles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_one": profiles_one},
    }
    return res


async def post_profiles(
    request: Request,
    db: Session,
    raw_data: schemas.PostProfiles,
):
    user_id: Union[int, float] = raw_data.user_id
    full_name: str = raw_data.full_name
    niche: str = raw_data.niche
    reputation_score: float = raw_data.reputation_score

    record_to_be_added = {
        "niche": niche,
        "user_id": user_id,
        "full_name": full_name,
        "reputation_score": reputation_score,
    }
    new_profiles = models.Profiles(**record_to_be_added)
    db.add(new_profiles)
    db.commit()
    # db.refresh(new_profiles)
    profiles_inserted_record = new_profiles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_inserted_record": profiles_inserted_record},
    }
    return res


async def put_profiles_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProfilesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    full_name: str = raw_data.full_name
    niche: str = raw_data.niche
    reputation_score: float = raw_data.reputation_score

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))
    profiles_edited_record = query.first()

    if profiles_edited_record:
        for key, value in {
            "id": id,
            "niche": niche,
            "user_id": user_id,
            "full_name": full_name,
            "reputation_score": reputation_score,
        }.items():
            setattr(profiles_edited_record, key, value)

        db.commit()

        # db.refresh(profiles_edited_record)

        profiles_edited_record = (
            profiles_edited_record.to_dict()
            if hasattr(profiles_edited_record, "to_dict")
            else vars(profiles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_edited_record": profiles_edited_record},
    }
    return res


async def delete_profiles_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        profiles_deleted = record_to_delete.to_dict()
    else:
        profiles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_deleted": profiles_deleted},
    }
    return res


async def get_deals(request: Request, db: Session):

    query = db.query(models.Deals)

    deals_all = query.all()
    deals_all = (
        [new_data.to_dict() for new_data in deals_all] if deals_all else deals_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"deals_all": deals_all},
    }
    return res


async def get_deals_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Deals)
    query = query.filter(and_(models.Deals.id == id))

    deals_one = query.first()

    deals_one = (
        (deals_one.to_dict() if hasattr(deals_one, "to_dict") else vars(deals_one))
        if deals_one
        else deals_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"deals_one": deals_one},
    }
    return res


async def post_deals(
    request: Request,
    db: Session,
    raw_data: schemas.PostDeals,
):
    owner_id: Union[int, float] = raw_data.owner_id
    brand_name: str = raw_data.brand_name
    platform: str = raw_data.platform
    budget: float = raw_data.budget
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "budget": budget,
        "owner_id": owner_id,
        "platform": platform,
        "brand_name": brand_name,
        "created_at_dt": created_at_dt,
    }
    new_deals = models.Deals(**record_to_be_added)
    db.add(new_deals)
    db.commit()
    # db.refresh(new_deals)
    deals_inserted_record = new_deals.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"deals_inserted_record": deals_inserted_record},
    }
    return res


async def put_deals_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutDealsId,
):
    id: Union[int, float] = raw_data.id
    owner_id: Union[int, float] = raw_data.owner_id
    brand_name: str = raw_data.brand_name
    platform: str = raw_data.platform
    budget: float = raw_data.budget
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Deals)
    query = query.filter(and_(models.Deals.id == id))
    deals_edited_record = query.first()

    if deals_edited_record:
        for key, value in {
            "id": id,
            "budget": budget,
            "owner_id": owner_id,
            "platform": platform,
            "brand_name": brand_name,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(deals_edited_record, key, value)

        db.commit()

        # db.refresh(deals_edited_record)

        deals_edited_record = (
            deals_edited_record.to_dict()
            if hasattr(deals_edited_record, "to_dict")
            else vars(deals_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"deals_edited_record": deals_edited_record},
    }
    return res


async def delete_deals_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Deals)
    query = query.filter(and_(models.Deals.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        deals_deleted = record_to_delete.to_dict()
    else:
        deals_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"deals_deleted": deals_deleted},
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
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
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
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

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
