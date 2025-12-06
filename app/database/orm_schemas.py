from sqlalchemy import Boolean, Integer, String
from sqlalchemy.orm import DeclarativeBase, Mapped
from sqlalchemy.testing.schema import mapped_column


class Base(DeclarativeBase):
    pass

class Operators(Base):
    __tablename__ = "operators"
    __table_args__ = {
        'extend_existing': True
    }

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    is_active: Mapped[bool] = mapped_column(Boolean)
    limit: Mapped[int] = mapped_column(Integer)
    sources: Mapped[str] = mapped_column(String)

class Leads(Base):
    __tablename__ = "leads"
    __table_args__ = {
        'extend_existing': True
    }

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    email: Mapped[str] = mapped_column(String)

