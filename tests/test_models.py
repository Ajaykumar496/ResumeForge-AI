import pytest

from models.resume import ResumeSchema, ResumeData


class TestResumeSchema:
    def setup_method(self):
        self.schema = ResumeSchema()

    def test_valid_minimal_resume(self):
        data = {"full_name": "John Doe", "email": "john@example.com"}
        errors = self.schema.validate(data)
        assert not errors

    def test_valid_full_resume(self):
        data = {
            "full_name": "John Doe",
            "email": "john@example.com",
            "phone": "+1 555-123-4567",
            "location": "New York, NY",
            "linkedin": "linkedin.com/in/johndoe",
            "website": "johndoe.com",
            "summary": "Experienced developer",
            "skills": ["Python", "JavaScript"],
            "experience": [
                {
                    "job_title": "Software Engineer",
                    "company": "Tech Corp",
                    "start_date": "Jan 2022",
                    "end_date": "Present",
                    "description": "Built things",
                }
            ],
            "education": [
                {
                    "degree": "B.S. Computer Science",
                    "institution": "MIT",
                    "graduation_date": "May 2021",
                }
            ],
            "certifications": ["AWS Solutions Architect"],
        }
        errors = self.schema.validate(data)
        assert not errors

    def test_missing_name_fails(self):
        data = {"email": "john@example.com"}
        errors = self.schema.validate(data)
        assert "full_name" in errors

    def test_missing_email_fails(self):
        data = {"full_name": "John Doe"}
        errors = self.schema.validate(data)
        assert "email" in errors

    def test_invalid_email_fails(self):
        data = {"full_name": "John Doe", "email": "not-an-email"}
        errors = self.schema.validate(data)
        assert "email" in errors


class TestResumeDataclass:
    def test_default_values(self):
        resume = ResumeData()
        assert resume.full_name == ""
        assert resume.skills == []
        assert resume.experience == []

    def test_set_values(self):
        resume = ResumeData(full_name="Jane Doe", email="jane@example.com")
        assert resume.full_name == "Jane Doe"
        assert resume.email == "jane@example.com"
