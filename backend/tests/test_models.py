import pytest
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.db.models import Department, QuestionPaper, Subject, User
from app.db.models.enums import ExamType, UserRole


def test_question_paper_relationships(db_session: Session) -> None:
    department = Department(name="Computer Science", code="CSE")
    subject = Subject(name="Databases", code="CS3401", department=department)
    user = User(email="admin@example.com", password_hash="hashed", role=UserRole.ADMIN)
    paper = QuestionPaper(
        title="Database Systems",
        subject=subject,
        department=department,
        semester=4,
        exam_type=ExamType.SEMESTER,
        academic_year="2026-2027",
        file_url="https://example.com/paper.pdf",
        uploaded_by_user=user,
    )
    db_session.add(paper)
    db_session.flush()

    assert paper.subject.department is department
    assert department.question_papers == [paper]
    assert user.uploaded_papers == [paper]


def test_question_paper_rejects_invalid_semester(db_session: Session) -> None:
    department = Department(name="Mathematics", code="MATH")
    subject = Subject(name="Algebra", code="MA1001", department=department)
    user = User(email="user@example.com", password_hash="hashed")
    paper = QuestionPaper(
        title="Algebra",
        subject=subject,
        department=department,
        semester=9,
        exam_type=ExamType.INTERNAL,
        academic_year="2026-2027",
        file_url="https://example.com/algebra.pdf",
        uploaded_by_user=user,
    )
    db_session.add(paper)

    with pytest.raises(IntegrityError):
        db_session.flush()
