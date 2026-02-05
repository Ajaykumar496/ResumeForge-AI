# ResumeForge AI

An AI-powered resume builder that helps you create professional, ATS-friendly resumes. Built with Python/Flask and integrated with OpenAI for intelligent content enhancement.

## Features

- **AI-Powered Enhancement** - Improve your professional summary and work experience descriptions using AI
- **Multiple Templates** - Choose from Professional, Creative, and Minimal resume designs
- **PDF Export** - Download your finished resume as a polished PDF
- **Live Preview** - See your resume update in real-time as you type
- **ATS-Friendly** - Templates designed to pass Applicant Tracking Systems
- **Responsive UI** - Works on desktop and mobile browsers

## Tech Stack

- **Backend**: Python 3.11+, Flask
- **Frontend**: HTML5, CSS3, JavaScript
- **AI**: OpenAI GPT API
- **PDF Generation**: WeasyPrint
- **Validation**: Marshmallow

## Project Structure

```
ResumeForge-AI/
├── app/
│   ├── __init__.py          # Flask app factory
│   ├── routes.py            # API and page routes
│   ├── static/
│   │   ├── css/style.css    # Application styles
│   │   └── js/
│   │       ├── app.js       # Common utilities
│   │       └── builder.js   # Resume builder logic
│   └── templates/
│       ├── base.html        # Base template
│       ├── index.html       # Landing page
│       ├── builder.html     # Resume builder page
│       └── templates.html   # Template gallery
├── models/
│   └── resume.py            # Data models and schemas
├── services/
│   ├── ai_service.py        # OpenAI integration
│   └── pdf_service.py       # PDF generation
├── resume_templates/
│   ├── professional.html    # Professional PDF template
│   ├── creative.html        # Creative PDF template
│   └── minimal.html         # Minimal PDF template
├── tests/
│   ├── test_app.py          # Route tests
│   ├── test_models.py       # Model/schema tests
│   └── test_pdf_service.py  # PDF service tests
├── config.py                # App configuration
├── run.py                   # Application entry point
├── requirements.txt         # Python dependencies
└── Dockerfile               # Container configuration
```

## Getting Started

### Prerequisites

- Python 3.11 or higher
- pip

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/Ajaykumar496/ResumeForge-AI.git
   cd ResumeForge-AI
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set up environment variables:
   ```bash
   cp .env.example .env
   # Edit .env and add your OpenAI API key
   ```

5. Run the application:
   ```bash
   python run.py
   ```

6. Open http://localhost:5000 in your browser.

### Running with Docker

```bash
docker build -t resumeforge-ai .
docker run -p 5000:5000 -e OPENAI_API_KEY=your-key resumeforge-ai
```

## Running Tests

```bash
pytest tests/ -v
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Landing page |
| GET | `/builder` | Resume builder |
| GET | `/templates` | Template gallery |
| GET | `/api/templates` | List available templates |
| POST | `/api/generate` | Generate AI-enhanced resume |
| POST | `/api/enhance-summary` | Enhance professional summary |
| POST | `/api/enhance-experience` | Enhance experience description |
| POST | `/api/export-pdf` | Export resume as PDF |

## License

MIT
