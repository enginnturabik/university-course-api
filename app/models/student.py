from typing import TYPE_CHECKING
from sqlalchemy import CheckConstraint, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column,relationship

from app.database import Base

if TYPE_CHECKING:
    from app.models.department import Department 

class Student(Base):
    __tablename__ = "students"

    __table_args__ = (
        CheckConstraint(
            "age >= 16 AND age <= 120",
            name="ck_students_age_range",
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)

    first_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    last_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    email: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        nullable=False,
    )

    age: Mapped[int] = mapped_column(nullable=False)

    department_id: Mapped[int] = mapped_column(
        ForeignKey("departments.id", ondelete="RESTRICT"),
        nullable=False,
    )

    department: Mapped["Department"] = relationship(
        back_populates="students",
    )