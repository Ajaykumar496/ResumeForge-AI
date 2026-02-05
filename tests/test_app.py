import pytest

from app import create_app


@pytest.fixture
def app():
    app = create_app("testing")
    yield app


@pytest.fixture
def client(app):
    return app.test_client()


class TestHomePage:
    def test_index_returns_200(self, client):
        response = client.get("/")
        assert response.status_code == 200

    def test_index_contains_title(self, client):
        response = client.get("/")
        assert b"ResumeForge AI" in response.data


class TestBuilderPage:
    def test_builder_returns_200(self, client):
        response = client.get("/builder")
        assert response.status_code == 200

    def test_builder_contains_form(self, client):
        response = client.get("/builder")
        assert b"resume-form" in response.data


class TestTemplatesPage:
    def test_templates_page_returns_200(self, client):
        response = client.get("/templates")
        assert response.status_code == 200


class TestAPITemplates:
    def test_list_templates(self, client):
        response = client.get("/api/templates")
        assert response.status_code == 200
        data = response.get_json()
        assert "templates" in data
        assert len(data["templates"]) == 3

    def test_templates_have_required_fields(self, client):
        response = client.get("/api/templates")
        data = response.get_json()
        for template in data["templates"]:
            assert "id" in template
            assert "name" in template
            assert "description" in template


class TestAPIGenerate:
    def test_generate_requires_data(self, client):
        response = client.post("/api/generate", json={})
        assert response.status_code == 400

    def test_generate_validates_email(self, client):
        response = client.post(
            "/api/generate",
            json={"full_name": "John Doe", "email": "invalid"},
        )
        assert response.status_code == 400

    def test_generate_requires_name(self, client):
        response = client.post(
            "/api/generate",
            json={"email": "john@example.com"},
        )
        assert response.status_code == 400


class TestAPIEnhanceSummary:
    def test_enhance_summary_requires_text(self, client):
        response = client.post("/api/enhance-summary", json={})
        assert response.status_code == 400

    def test_enhance_summary_requires_json(self, client):
        response = client.post("/api/enhance-summary",
                               content_type="application/json")
        assert response.status_code == 400


class TestAPIEnhanceExperience:
    def test_enhance_experience_requires_description(self, client):
        response = client.post("/api/enhance-experience", json={})
        assert response.status_code == 400


class TestAPIExportPDF:
    def test_export_pdf_requires_data(self, client):
        response = client.post("/api/export-pdf",
                               content_type="application/json")
        assert response.status_code == 400
