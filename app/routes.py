from flask import Blueprint, render_template, request, jsonify, current_app

from models.resume import ResumeData, ResumeSchema
from services.ai_service import AIResumeService
from services.pdf_service import PDFService

main_bp = Blueprint("main", __name__)
api_bp = Blueprint("api", __name__)

resume_schema = ResumeSchema()


@main_bp.route("/")
def index():
    return render_template("index.html")


@main_bp.route("/builder")
def builder():
    return render_template("builder.html")


@main_bp.route("/templates")
def templates_page():
    return render_template("templates.html")


@api_bp.route("/generate", methods=["POST"])
def generate_resume():
    """Generate AI-enhanced resume content from user input."""
    data = request.get_json()
    if not data:
        return jsonify({"error": "No data provided"}), 400

    errors = resume_schema.validate(data)
    if errors:
        return jsonify({"error": "Validation failed", "details": errors}), 400

    api_key = current_app.config.get("OPENAI_API_KEY")
    if not api_key:
        return jsonify({"error": "OpenAI API key not configured"}), 500

    ai_service = AIResumeService(api_key)
    enhanced = ai_service.enhance_resume(data)
    return jsonify({"resume": enhanced})


@api_bp.route("/enhance-summary", methods=["POST"])
def enhance_summary():
    """Use AI to improve a professional summary."""
    data = request.get_json()
    if not data or "summary" not in data:
        return jsonify({"error": "Summary text is required"}), 400

    api_key = current_app.config.get("OPENAI_API_KEY")
    if not api_key:
        return jsonify({"error": "OpenAI API key not configured"}), 500

    ai_service = AIResumeService(api_key)
    enhanced = ai_service.enhance_summary(
        data["summary"], data.get("job_title", "")
    )
    return jsonify({"enhanced_summary": enhanced})


@api_bp.route("/enhance-experience", methods=["POST"])
def enhance_experience():
    """Use AI to improve work experience bullet points."""
    data = request.get_json()
    if not data or "description" not in data:
        return jsonify({"error": "Experience description is required"}), 400

    api_key = current_app.config.get("OPENAI_API_KEY")
    if not api_key:
        return jsonify({"error": "OpenAI API key not configured"}), 500

    ai_service = AIResumeService(api_key)
    enhanced = ai_service.enhance_experience(
        data["description"], data.get("job_title", "")
    )
    return jsonify({"enhanced_description": enhanced})


@api_bp.route("/export-pdf", methods=["POST"])
def export_pdf():
    """Export resume as PDF."""
    data = request.get_json()
    if not data:
        return jsonify({"error": "No resume data provided"}), 400

    template_name = data.get("template", "professional")
    pdf_service = PDFService()
    pdf_bytes = pdf_service.generate_pdf(data.get("resume", {}), template_name)

    if pdf_bytes is None:
        return jsonify({"error": "PDF generation failed"}), 500

    from flask import send_file
    import io

    return send_file(
        io.BytesIO(pdf_bytes),
        mimetype="application/pdf",
        as_attachment=True,
        download_name="resume.pdf",
    )


@api_bp.route("/templates", methods=["GET"])
def list_templates():
    """List available resume templates."""
    templates = [
        {
            "id": "professional",
            "name": "Professional",
            "description": "Clean, modern layout ideal for corporate roles",
        },
        {
            "id": "creative",
            "name": "Creative",
            "description": "Bold design with color accents for creative fields",
        },
        {
            "id": "minimal",
            "name": "Minimal",
            "description": "Simple and elegant with focus on content",
        },
    ]
    return jsonify({"templates": templates})
