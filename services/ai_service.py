import openai


class AIResumeService:
    """Service for AI-powered resume enhancement using OpenAI."""

    def __init__(self, api_key: str):
        self.client = openai.OpenAI(api_key=api_key)

    def enhance_resume(self, resume_data: dict) -> dict:
        """Enhance the full resume with AI improvements."""
        enhanced = dict(resume_data)

        if resume_data.get("summary"):
            enhanced["summary"] = self.enhance_summary(
                resume_data["summary"],
                resume_data.get("experience", [{}])[0].get("job_title", ""),
            )

        if resume_data.get("experience"):
            enhanced_exp = []
            for exp in resume_data["experience"]:
                if exp.get("description"):
                    exp = dict(exp)
                    exp["description"] = self.enhance_experience(
                        exp["description"], exp.get("job_title", "")
                    )
                enhanced_exp.append(exp)
            enhanced["experience"] = enhanced_exp

        return enhanced

    def enhance_summary(self, summary: str, job_title: str = "") -> str:
        """Enhance a professional summary using AI."""
        context = f" for a {job_title} position" if job_title else ""
        prompt = (
            f"Improve this professional resume summary{context}. "
            f"Make it concise, impactful, and ATS-friendly. "
            f"Use strong action words and quantify achievements where possible. "
            f"Keep it to 2-3 sentences.\n\n"
            f"Original summary:\n{summary}"
        )

        response = self.client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {
                    "role": "system",
                    "content": "You are an expert resume writer. Provide only the improved text without any explanation or prefixes.",
                },
                {"role": "user", "content": prompt},
            ],
            max_tokens=300,
            temperature=0.7,
        )
        return response.choices[0].message.content.strip()

    def enhance_experience(self, description: str, job_title: str = "") -> str:
        """Enhance work experience bullet points using AI."""
        context = f" for a {job_title} role" if job_title else ""
        prompt = (
            f"Improve these work experience bullet points{context}. "
            f"Use strong action verbs, quantify results where possible, "
            f"and make them ATS-friendly. Format as bullet points.\n\n"
            f"Original:\n{description}"
        )

        response = self.client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {
                    "role": "system",
                    "content": "You are an expert resume writer. Provide only the improved bullet points without any explanation.",
                },
                {"role": "user", "content": prompt},
            ],
            max_tokens=500,
            temperature=0.7,
        )
        return response.choices[0].message.content.strip()

    def suggest_skills(self, job_title: str, current_skills: list) -> list:
        """Suggest additional relevant skills based on job title."""
        skills_str = ", ".join(current_skills) if current_skills else "none listed"
        prompt = (
            f"For a {job_title} position, suggest 5-10 additional relevant skills "
            f"that are commonly sought by employers. "
            f"Current skills: {skills_str}. "
            f"Return only a comma-separated list of skills."
        )

        response = self.client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {
                    "role": "system",
                    "content": "You are an expert career advisor. Provide only the comma-separated skill list.",
                },
                {"role": "user", "content": prompt},
            ],
            max_tokens=200,
            temperature=0.7,
        )
        skills_text = response.choices[0].message.content.strip()
        return [s.strip() for s in skills_text.split(",") if s.strip()]
