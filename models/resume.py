from dataclasses import dataclass, field
from marshmallow import Schema, fields as ma_fields


@dataclass
class Experience:
    job_title: str = ""
    company: str = ""
    location: str = ""
    start_date: str = ""
    end_date: str = ""
    description: str = ""


@dataclass
class Education:
    degree: str = ""
    institution: str = ""
    location: str = ""
    graduation_date: str = ""
    gpa: str = ""


@dataclass
class ResumeData:
    full_name: str = ""
    email: str = ""
    phone: str = ""
    location: str = ""
    linkedin: str = ""
    website: str = ""
    summary: str = ""
    skills: list = field(default_factory=list)
    experience: list = field(default_factory=list)
    education: list = field(default_factory=list)
    certifications: list = field(default_factory=list)


class ExperienceSchema(Schema):
    job_title = ma_fields.Str(required=False)
    company = ma_fields.Str(required=False)
    location = ma_fields.Str(required=False)
    start_date = ma_fields.Str(required=False)
    end_date = ma_fields.Str(required=False)
    description = ma_fields.Str(required=False)


class EducationSchema(Schema):
    degree = ma_fields.Str(required=False)
    institution = ma_fields.Str(required=False)
    location = ma_fields.Str(required=False)
    graduation_date = ma_fields.Str(required=False)
    gpa = ma_fields.Str(required=False)


class ResumeSchema(Schema):
    full_name = ma_fields.Str(required=True)
    email = ma_fields.Email(required=True)
    phone = ma_fields.Str(required=False)
    location = ma_fields.Str(required=False)
    linkedin = ma_fields.Str(required=False)
    website = ma_fields.Str(required=False)
    summary = ma_fields.Str(required=False)
    skills = ma_fields.List(ma_fields.Str(), required=False)
    experience = ma_fields.List(ma_fields.Nested(ExperienceSchema), required=False)
    education = ma_fields.List(ma_fields.Nested(EducationSchema), required=False)
    certifications = ma_fields.List(ma_fields.Str(), required=False)
