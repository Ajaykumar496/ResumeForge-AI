import pytest

from services.pdf_service import PDFService


class TestPDFService:
    def setup_method(self):
        self.service = PDFService()

    def test_render_html_preview(self):
        data = {
            "full_name": "John Doe",
            "email": "john@example.com",
            "summary": "A great engineer",
            "skills": ["Python", "Flask"],
        }
        html = self.service.render_html_preview(data, "professional")
        assert "John Doe" in html
        assert "john@example.com" in html
        assert "Python" in html

    def test_render_html_creative_template(self):
        data = {"full_name": "Jane Doe", "email": "jane@example.com"}
        html = self.service.render_html_preview(data, "creative")
        assert "Jane Doe" in html

    def test_render_html_minimal_template(self):
        data = {"full_name": "Bob Smith", "email": "bob@example.com"}
        html = self.service.render_html_preview(data, "minimal")
        assert "Bob Smith" in html

    def test_unknown_template_falls_back(self):
        data = {"full_name": "Test User"}
        html = self.service.render_html_preview(data, "nonexistent")
        assert "Test User" in html
