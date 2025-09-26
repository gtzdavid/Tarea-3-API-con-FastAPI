import os
import json
from typing import Optional, List
from fastapi import FastAPI, Depends, HTTPException, status, Header, APIRouter, Security
from fastapi.security import APIKeyHeader
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from pydantic import BaseModel, Field

from dotenv import load_dotenv
from database import SessionLocal, create_tables
from models import User




# Esquema Pydantic
class UserCreate(BaseModel):
    user_name: str = Field(..., title="Nombre de usuario")
    user_id: int = Field(..., title="ID de usuario")
    user_email: str = Field(..., title="Correo electrónico del usuario")
    age: Optional[int] = Field(None, title="Edad")
    recommendations: List[str] = Field([], title="Lista de recomendaciones")
    ZIP: Optional[str] = Field(None, title="Código postal")

class UserUpdate(BaseModel):
    user_name: Optional[str] = Field(None, title="Nombre de usuario")
    user_email: Optional[str] = Field(None, title="Correo electrónico del usuario")
    age: Optional[int] = Field(None, title="Edad")
    recommendations: Optional[List[str]] = Field(None, title="Lista de recomendaciones")
    ZIP: Optional[str] = Field(None, title="Código postal")

class UserOut(BaseModel):
    user_id: int
    user_name: str
    user_email: str
    age: Optional[int]
    recommendations: List[str]
    ZIP: Optional[str]

    class Config:
        # Permite la conversión de modelos SQLAlchemy a Pydantic
        from_attributes = True