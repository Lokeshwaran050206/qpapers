from enum import StrEnum


class UserRole(StrEnum):
    ADMIN = "admin"
    USER = "user"


class ExamType(StrEnum):
    INTERNAL = "internal"
    MODEL = "model"
    SEMESTER = "semester"
