from sqlalchemy.orm import Session, aliased
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_abhigyans(db: Session):

    query = db.query(models.Abhigyans)

    abhigyans_all = query.all()
    abhigyans_all = (
        [new_data.to_dict() for new_data in abhigyans_all]
        if abhigyans_all
        else abhigyans_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"abhigyans_all": abhigyans_all},
    }
    return res


async def get_abhigyans_id(db: Session, id: int):

    query = db.query(models.Abhigyans)
    query = query.filter(and_(models.Abhigyans.id == id))

    abhigyans_one = query.first()

    abhigyans_one = (
        (
            abhigyans_one.to_dict()
            if hasattr(abhigyans_one, "to_dict")
            else vars(abhigyans_one)
        )
        if abhigyans_one
        else abhigyans_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"abhigyans_one": abhigyans_one},
    }
    return res


async def post_abhigyans(db: Session, raw_data: schemas.PostAbhigyans):
    name: str = raw_data.name
    description: str = raw_data.description

    record_to_be_added = {"name": name, "description": description}
    new_abhigyans = models.Abhigyans(**record_to_be_added)
    db.add(new_abhigyans)
    db.commit()
    db.refresh(new_abhigyans)
    abhigyans_inserted_record = new_abhigyans.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"abhigyans_inserted_record": abhigyans_inserted_record},
    }
    return res


async def put_abhigyans_id(db: Session, raw_data: schemas.PutAbhigyansId):
    id: int = raw_data.id
    name: str = raw_data.name
    description: str = raw_data.description

    query = db.query(models.Abhigyans)
    query = query.filter(and_(models.Abhigyans.id == id))
    abhigyans_edited_record = query.first()

    if abhigyans_edited_record:
        for key, value in {"id": id, "name": name, "description": description}.items():
            setattr(abhigyans_edited_record, key, value)

        db.commit()
        db.refresh(abhigyans_edited_record)

        abhigyans_edited_record = (
            abhigyans_edited_record.to_dict()
            if hasattr(abhigyans_edited_record, "to_dict")
            else vars(abhigyans_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"abhigyans_edited_record": abhigyans_edited_record},
    }
    return res


async def delete_abhigyans_id(db: Session, id: int):

    query = db.query(models.Abhigyans)
    query = query.filter(and_(models.Abhigyans.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        abhigyans_deleted = record_to_delete.to_dict()
    else:
        abhigyans_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"abhigyans_deleted": abhigyans_deleted},
    }
    return res


async def get_abhigyan_states(db: Session):

    query = db.query(models.AbhigyanStates)

    abhigyan_states_all = query.all()
    abhigyan_states_all = (
        [new_data.to_dict() for new_data in abhigyan_states_all]
        if abhigyan_states_all
        else abhigyan_states_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"abhigyan_states_all": abhigyan_states_all},
    }
    return res


async def get_abhigyan_states_id(db: Session, id: int):

    query = db.query(models.AbhigyanStates)
    query = query.filter(and_(models.AbhigyanStates.id == id))

    abhigyan_states_one = query.first()

    abhigyan_states_one = (
        (
            abhigyan_states_one.to_dict()
            if hasattr(abhigyan_states_one, "to_dict")
            else vars(abhigyan_states_one)
        )
        if abhigyan_states_one
        else abhigyan_states_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"abhigyan_states_one": abhigyan_states_one},
    }
    return res


async def post_abhigyan_states(db: Session, raw_data: schemas.PostAbhigyanStates):
    abhigyan_id: int = raw_data.abhigyan_id
    state_description: str = raw_data.state_description
    recorded_at: str = raw_data.recorded_at

    record_to_be_added = {
        "abhigyan_id": abhigyan_id,
        "recorded_at": recorded_at,
        "state_description": state_description,
    }
    new_abhigyan_states = models.AbhigyanStates(**record_to_be_added)
    db.add(new_abhigyan_states)
    db.commit()
    db.refresh(new_abhigyan_states)
    abhigyan_states_inserted_record = new_abhigyan_states.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"abhigyan_states_inserted_record": abhigyan_states_inserted_record},
    }
    return res


async def put_abhigyan_states_id(db: Session, raw_data: schemas.PutAbhigyanStatesId):
    id: int = raw_data.id
    abhigyan_id: int = raw_data.abhigyan_id
    state_description: str = raw_data.state_description
    recorded_at: str = raw_data.recorded_at

    query = db.query(models.AbhigyanStates)
    query = query.filter(and_(models.AbhigyanStates.id == id))
    abhigyan_states_edited_record = query.first()

    if abhigyan_states_edited_record:
        for key, value in {
            "id": id,
            "abhigyan_id": abhigyan_id,
            "recorded_at": recorded_at,
            "state_description": state_description,
        }.items():
            setattr(abhigyan_states_edited_record, key, value)

        db.commit()
        db.refresh(abhigyan_states_edited_record)

        abhigyan_states_edited_record = (
            abhigyan_states_edited_record.to_dict()
            if hasattr(abhigyan_states_edited_record, "to_dict")
            else vars(abhigyan_states_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"abhigyan_states_edited_record": abhigyan_states_edited_record},
    }
    return res


async def delete_abhigyan_states_id(db: Session, id: int):

    query = db.query(models.AbhigyanStates)
    query = query.filter(and_(models.AbhigyanStates.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        abhigyan_states_deleted = record_to_delete.to_dict()
    else:
        abhigyan_states_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"abhigyan_states_deleted": abhigyan_states_deleted},
    }
    return res


async def get_abhigyan_locations(db: Session):

    query = db.query(models.AbhigyanLocations)

    abhigyan_locations_all = query.all()
    abhigyan_locations_all = (
        [new_data.to_dict() for new_data in abhigyan_locations_all]
        if abhigyan_locations_all
        else abhigyan_locations_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"abhigyan_locations_all": abhigyan_locations_all},
    }
    return res


async def get_abhigyan_locations_id(db: Session, id: int):

    query = db.query(models.AbhigyanLocations)
    query = query.filter(and_(models.AbhigyanLocations.id == id))

    abhigyan_locations_one = query.first()

    abhigyan_locations_one = (
        (
            abhigyan_locations_one.to_dict()
            if hasattr(abhigyan_locations_one, "to_dict")
            else vars(abhigyan_locations_one)
        )
        if abhigyan_locations_one
        else abhigyan_locations_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"abhigyan_locations_one": abhigyan_locations_one},
    }
    return res


async def post_abhigyan_locations(db: Session, raw_data: schemas.PostAbhigyanLocations):
    abhigyan_id: int = raw_data.abhigyan_id
    location_description: str = raw_data.location_description
    located_at: str = raw_data.located_at

    record_to_be_added = {
        "located_at": located_at,
        "abhigyan_id": abhigyan_id,
        "location_description": location_description,
    }
    new_abhigyan_locations = models.AbhigyanLocations(**record_to_be_added)
    db.add(new_abhigyan_locations)
    db.commit()
    db.refresh(new_abhigyan_locations)
    abhigyan_locations_inserted_record = new_abhigyan_locations.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "abhigyan_locations_inserted_record": abhigyan_locations_inserted_record
        },
    }
    return res


async def put_abhigyan_locations_id(
    db: Session, raw_data: schemas.PutAbhigyanLocationsId
):
    id: int = raw_data.id
    abhigyan_id: int = raw_data.abhigyan_id
    location_description: str = raw_data.location_description
    located_at: str = raw_data.located_at

    query = db.query(models.AbhigyanLocations)
    query = query.filter(and_(models.AbhigyanLocations.id == id))
    abhigyan_locations_edited_record = query.first()

    if abhigyan_locations_edited_record:
        for key, value in {
            "id": id,
            "located_at": located_at,
            "abhigyan_id": abhigyan_id,
            "location_description": location_description,
        }.items():
            setattr(abhigyan_locations_edited_record, key, value)

        db.commit()
        db.refresh(abhigyan_locations_edited_record)

        abhigyan_locations_edited_record = (
            abhigyan_locations_edited_record.to_dict()
            if hasattr(abhigyan_locations_edited_record, "to_dict")
            else vars(abhigyan_locations_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"abhigyan_locations_edited_record": abhigyan_locations_edited_record},
    }
    return res


async def delete_abhigyan_locations_id(db: Session, id: int):

    query = db.query(models.AbhigyanLocations)
    query = query.filter(and_(models.AbhigyanLocations.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        abhigyan_locations_deleted = record_to_delete.to_dict()
    else:
        abhigyan_locations_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"abhigyan_locations_deleted": abhigyan_locations_deleted},
    }
    return res


async def get_abhigyan_events(db: Session):

    query = db.query(models.AbhigyanEvents)

    abhigyan_events_all = query.all()
    abhigyan_events_all = (
        [new_data.to_dict() for new_data in abhigyan_events_all]
        if abhigyan_events_all
        else abhigyan_events_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"abhigyan_events_all": abhigyan_events_all},
    }
    return res


async def get_abhigyan_events_id(db: Session, id: int):

    query = db.query(models.AbhigyanEvents)
    query = query.filter(and_(models.AbhigyanEvents.id == id))

    abhigyan_events_one = query.first()

    abhigyan_events_one = (
        (
            abhigyan_events_one.to_dict()
            if hasattr(abhigyan_events_one, "to_dict")
            else vars(abhigyan_events_one)
        )
        if abhigyan_events_one
        else abhigyan_events_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"abhigyan_events_one": abhigyan_events_one},
    }
    return res


async def post_abhigyan_events(db: Session, raw_data: schemas.PostAbhigyanEvents):
    abhigyan_id: int = raw_data.abhigyan_id
    event_description: str = raw_data.event_description
    event_timestamp: str = raw_data.event_timestamp

    record_to_be_added = {
        "abhigyan_id": abhigyan_id,
        "event_timestamp": event_timestamp,
        "event_description": event_description,
    }
    new_abhigyan_events = models.AbhigyanEvents(**record_to_be_added)
    db.add(new_abhigyan_events)
    db.commit()
    db.refresh(new_abhigyan_events)
    abhigyan_events_inserted_record = new_abhigyan_events.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"abhigyan_events_inserted_record": abhigyan_events_inserted_record},
    }
    return res


async def put_abhigyan_events_id(db: Session, raw_data: schemas.PutAbhigyanEventsId):
    id: int = raw_data.id
    abhigyan_id: int = raw_data.abhigyan_id
    event_description: str = raw_data.event_description
    event_timestamp: str = raw_data.event_timestamp

    query = db.query(models.AbhigyanEvents)
    query = query.filter(and_(models.AbhigyanEvents.id == id))
    abhigyan_events_edited_record = query.first()

    if abhigyan_events_edited_record:
        for key, value in {
            "id": id,
            "abhigyan_id": abhigyan_id,
            "event_timestamp": event_timestamp,
            "event_description": event_description,
        }.items():
            setattr(abhigyan_events_edited_record, key, value)

        db.commit()
        db.refresh(abhigyan_events_edited_record)

        abhigyan_events_edited_record = (
            abhigyan_events_edited_record.to_dict()
            if hasattr(abhigyan_events_edited_record, "to_dict")
            else vars(abhigyan_events_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"abhigyan_events_edited_record": abhigyan_events_edited_record},
    }
    return res


async def delete_abhigyan_events_id(db: Session, id: int):

    query = db.query(models.AbhigyanEvents)
    query = query.filter(and_(models.AbhigyanEvents.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        abhigyan_events_deleted = record_to_delete.to_dict()
    else:
        abhigyan_events_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"abhigyan_events_deleted": abhigyan_events_deleted},
    }
    return res
