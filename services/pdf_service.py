import os
from jinja2 import Environment, FileSystemLoader


class PDFService:
    """Service for generating PDF resumes from templates."""

    TEMPLATE_DIR = os.path.join(
        os.path.dirname(os.path.dirname(__file__)), "resume_templates"
    )

    def __init__(self):
        self.jinja_env = Environment(
            loader=FileSystemLoader(self.TEMPLATE_DIR),
            autoescape=True,
        )

    def generate_pdf(self, resume_data: dict, template_name: str = "professional") -> bytes | None:
        """Generate a PDF from resume data using a specified template."""
        try:
            from weasyprint import HTML

            html_content = self._render_html(resume_data, template_name)
            pdf_bytes = HTML(string=html_content).write_pdf()
            return pdf_bytes
        except ImportError:
            return self._generate_fallback(resume_data, template_name)
        except Exception:
            return None

    def render_html_preview(self, resume_data: dict, template_name: str = "professional") -> str:
        """Render resume as HTML for preview."""
        return self._render_html(resume_data, template_name)

    def _render_html(self, resume_data: dict, template_name: str) -> str:
        """Render resume data into HTML using a Jinja2 template."""
        template_file = f"{template_name}.html"
        try:
            template = self.jinja_env.get_template(template_file)
        except Exception:
            template = self.jinja_env.get_template("professional.html")

        return template.render(resume=resume_data)

    def _generate_fallback(self, resume_data: dict, template_name: str) -> bytes | None:
        """Fallback PDF generation without WeasyPrint (returns None)."""
        return None
