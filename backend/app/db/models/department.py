from typing import TYPE_CHECKING

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base

if TYPE_CHECKING:
    from app.db.models.question_paper import QuestionPaper
    from app.db.models.subject import Subject


class Department(Base):
    __tablename__ = "departments"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(150), unique=True)
    code: Mapped[str] = mapped_column(String(20), unique=True, index=True)

    subjects: Mapped[list["Subject"]] = relationship(back_populates="department")
    question_papers: Mapped[list["QuestionPaper"]] = relationship(
        back_populates="department"
    )
