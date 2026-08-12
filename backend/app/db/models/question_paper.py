from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    Enum,
    ForeignKey,
    ForeignKeyConstraint,
    Index,
    Integer,
    String,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base
from app.db.models.enums import ExamType

if TYPE_CHECKING:
    from app.db.models.department import Department
    from app.db.models.subject import Subject
    from app.db.models.user import User


class QuestionPaper(Base):
    __tablename__ = "question_papers"
    __table_args__ = (
        CheckConstraint("semester BETWEEN 1 AND 8", name="semester_range"),
        ForeignKeyConstraint(
            ["subject_id", "department_id"],
            ["subjects.id", "subjects.department_id"],
            name="subject_department",
        ),
        Index("subject_semester", "subject_id", "semester"),
        Index("department_academic_year", "department_id", "academic_year"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(255))
    subject_id: Mapped[int] = mapped_column(Integer)
    department_id: Mapped[int] = mapped_column(ForeignKey("departments.id"))
    semester: Mapped[int] = mapped_column(Integer)
    exam_type: Mapped[ExamType] = mapped_column(Enum(ExamType, name="exam_type"))
    academic_year: Mapped[str] = mapped_column(String(9))
    file_url: Mapped[str] = mapped_column(String(2048))
    cloudinary_public_id: Mapped[str | None] = mapped_column(String(255), unique=True)
    uploaded_by: Mapped[int] = mapped_column(ForeignKey("users.id"))
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )

    subject: Mapped["Subject"] = relationship(
        back_populates="question_papers", overlaps="department,question_papers"
    )
    department: Mapped["Department"] = relationship(
        back_populates="question_papers", overlaps="subject"
    )
    uploaded_by_user: Mapped["User"] = relationship(back_populates="uploaded_papers")
