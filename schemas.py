from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Abhigyans(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None


class ReadAbhigyans(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    class Config:
        from_attributes = True


class AbhigyanStates(BaseModel):
    abhigyan_id: Optional[int]=None
    state_description: Optional[str]=None
    recorded_at: Optional[Any]=None


class ReadAbhigyanStates(BaseModel):
    abhigyan_id: Optional[int]=None
    state_description: Optional[str]=None
    recorded_at: Optional[Any]=None
    class Config:
        from_attributes = True


class AbhigyanLocations(BaseModel):
    abhigyan_id: Optional[int]=None
    location_description: Optional[str]=None
    located_at: Optional[Any]=None


class ReadAbhigyanLocations(BaseModel):
    abhigyan_id: Optional[int]=None
    location_description: Optional[str]=None
    located_at: Optional[Any]=None
    class Config:
        from_attributes = True


class AbhigyanEvents(BaseModel):
    abhigyan_id: Optional[int]=None
    event_description: Optional[str]=None
    event_timestamp: Optional[Any]=None


class ReadAbhigyanEvents(BaseModel):
    abhigyan_id: Optional[int]=None
    event_description: Optional[str]=None
    event_timestamp: Optional[Any]=None
    class Config:
        from_attributes = True




class PostAbhigyans(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None

    class Config:
        from_attributes = True



class PutAbhigyansId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None

    class Config:
        from_attributes = True



class PostAbhigyanStates(BaseModel):
    abhigyan_id: Optional[int]=None
    state_description: Optional[str]=None
    recorded_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutAbhigyanStatesId(BaseModel):
    id: Optional[int]=None
    abhigyan_id: Optional[int]=None
    state_description: Optional[str]=None
    recorded_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostAbhigyanLocations(BaseModel):
    abhigyan_id: Optional[int]=None
    location_description: Optional[str]=None
    located_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutAbhigyanLocationsId(BaseModel):
    id: Optional[int]=None
    abhigyan_id: Optional[int]=None
    location_description: Optional[str]=None
    located_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostAbhigyanEvents(BaseModel):
    abhigyan_id: Optional[int]=None
    event_description: Optional[str]=None
    event_timestamp: Optional[str]=None

    class Config:
        from_attributes = True



class PutAbhigyanEventsId(BaseModel):
    id: Optional[int]=None
    abhigyan_id: Optional[int]=None
    event_description: Optional[str]=None
    event_timestamp: Optional[str]=None

    class Config:
        from_attributes = True

