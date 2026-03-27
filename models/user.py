"""User model with Pydantic"""

from typing import Optional, Dict, Any
from pydantic import BaseModel, ConfigDict


class Geo(BaseModel):
    """Geolocation coordinates"""
    lat: Optional[str] = None
    lng: Optional[str] = None

    model_config = ConfigDict(populate_by_name=True, extra="ignore")


class Address(BaseModel):
    """User address"""
    street: Optional[str] = None
    suite: Optional[str] = None
    city: Optional[str] = None
    zipcode: Optional[str] = None
    geo: Optional[Geo] = None

    model_config = ConfigDict(populate_by_name=True, extra="ignore")


class Company(BaseModel):
    """User company"""
    name: Optional[str] = None
    catchPhrase: Optional[str] = None
    bs: Optional[str] = None

    model_config = ConfigDict(populate_by_name=True, extra="ignore")


class User(BaseModel):
    """User entity"""
    id: Optional[int] = None
    name: Optional[str] = None
    username: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    website: Optional[str] = None
    address: Optional[Dict[str, Any]] = None
    company: Optional[Dict[str, Any]] = None

    model_config = ConfigDict(populate_by_name=True, extra="ignore")