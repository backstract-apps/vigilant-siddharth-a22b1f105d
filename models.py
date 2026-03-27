from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = "users"

    id = Column(String, primary_key=True)
    email = Column(String)
    name = Column(String)
    password_hash = Column(String)
    created_at = Column(Time, server_default=text("now()"))
    updated_at = Column(Time, server_default=text("now()"))


class Projects(Base):
    __tablename__ = "projects"

    id = Column(String, primary_key=True)
    name = Column(String)
    description = Column(String, nullable=True)
    owner_id = Column(String)
    created_at = Column(Time, server_default=text("now()"))
    updated_at = Column(Time, server_default=text("now()"))


class Tasks(Base):
    __tablename__ = "tasks"

    id = Column(String, primary_key=True)
    title = Column(String)
    description = Column(String, nullable=True)
    due_date = Column(Time, nullable=True, server_default=text("now()"))
    priority = Column(String)
    status = Column(String)
    project_id = Column(String, nullable=True)
    assigned_to_id = Column(String, nullable=True)
    created_by_id = Column(String)
    created_at = Column(Time, server_default=text("now()"))
    updated_at = Column(Time, server_default=text("now()"))


