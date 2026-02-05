/**
 * ResumeForge AI - Resume Builder JavaScript
 */

let experienceCount = 1;
let educationCount = 1;
let currentResumeData = null;

function collectFormData() {
    const form = document.getElementById("resume-form");
    const data = {
        full_name: form.full_name.value,
        email: form.email.value,
        phone: form.phone.value,
        location: form.location.value,
        linkedin: form.linkedin.value,
        website: form.website.value,
        summary: form.summary.value,
        skills: form.skills.value
            .split(",")
            .map((s) => s.trim())
            .filter(Boolean),
        experience: [],
        education: [],
    };

    for (let i = 0; i < experienceCount; i++) {
        const title = form[`exp_title_${i}`];
        if (title) {
            data.experience.push({
                job_title: title.value,
                company: form[`exp_company_${i}`].value,
                start_date: form[`exp_start_${i}`].value,
                end_date: form[`exp_end_${i}`].value,
                description: form[`exp_desc_${i}`].value,
            });
        }
    }

    for (let i = 0; i < educationCount; i++) {
        const degree = form[`edu_degree_${i}`];
        if (degree) {
            data.education.push({
                degree: degree.value,
                institution: form[`edu_institution_${i}`].value,
                graduation_date: form[`edu_date_${i}`].value,
                gpa: form[`edu_gpa_${i}`].value,
            });
        }
    }

    return data;
}

function addExperience() {
    const container = document.getElementById("experience-container");
    const i = experienceCount;
    const html = `
        <div class="experience-entry" data-index="${i}">
            <hr style="margin: 1rem 0; border-color: var(--border);">
            <div class="form-row">
                <div class="form-group">
                    <label>Job Title</label>
                    <input type="text" name="exp_title_${i}" placeholder="Software Engineer">
                </div>
                <div class="form-group">
                    <label>Company</label>
                    <input type="text" name="exp_company_${i}" placeholder="Tech Corp">
                </div>
            </div>
            <div class="form-row">
                <div class="form-group">
                    <label>Start Date</label>
                    <input type="text" name="exp_start_${i}" placeholder="Jan 2022">
                </div>
                <div class="form-group">
                    <label>End Date</label>
                    <input type="text" name="exp_end_${i}" placeholder="Present">
                </div>
            </div>
            <div class="form-group">
                <label>Description</label>
                <textarea name="exp_desc_${i}" rows="3" placeholder="Describe your responsibilities..."></textarea>
                <button type="button" class="btn btn-ai" onclick="enhanceExperience(${i})">&#9733; Enhance with AI</button>
            </div>
        </div>
    `;
    container.insertAdjacentHTML("beforeend", html);
    experienceCount++;
}

function addEducation() {
    const container = document.getElementById("education-container");
    const i = educationCount;
    const html = `
        <div class="education-entry" data-index="${i}">
            <hr style="margin: 1rem 0; border-color: var(--border);">
            <div class="form-row">
                <div class="form-group">
                    <label>Degree</label>
                    <input type="text" name="edu_degree_${i}" placeholder="B.S. Computer Science">
                </div>
                <div class="form-group">
                    <label>Institution</label>
                    <input type="text" name="edu_institution_${i}" placeholder="University of Technology">
                </div>
            </div>
            <div class="form-row">
                <div class="form-group">
                    <label>Graduation Date</label>
                    <input type="text" name="edu_date_${i}" placeholder="May 2021">
                </div>
                <div class="form-group">
                    <label>GPA (optional)</label>
                    <input type="text" name="edu_gpa_${i}" placeholder="3.8/4.0">
                </div>
            </div>
        </div>
    `;
    container.insertAdjacentHTML("beforeend", html);
    educationCount++;
}

async function enhanceSummary() {
    const summary = document.getElementById("summary");
    if (!summary.value.trim()) {
        showToast("Please enter a summary first", "error");
        return;
    }

    const btn = event.target;
    btn.classList.add("loading");
    btn.innerHTML = '<span class="spinner"></span> Enhancing...';

    try {
        const response = await apiRequest("/enhance-summary", {
            summary: summary.value,
            job_title: document.querySelector('[name="exp_title_0"]')?.value || "",
        });
        const result = await response.json();
        summary.value = result.enhanced_summary;
        showToast("Summary enhanced!");
    } catch (err) {
        showToast(err.message, "error");
    } finally {
        btn.classList.remove("loading");
        btn.innerHTML = "&#9733; Enhance with AI";
    }
}

async function enhanceExperience(index) {
    const desc = document.querySelector(`[name="exp_desc_${index}"]`);
    if (!desc.value.trim()) {
        showToast("Please enter a description first", "error");
        return;
    }

    const btn = event.target;
    btn.classList.add("loading");
    btn.innerHTML = '<span class="spinner"></span> Enhancing...';

    try {
        const response = await apiRequest("/enhance-experience", {
            description: desc.value,
            job_title:
                document.querySelector(`[name="exp_title_${index}"]`)?.value || "",
        });
        const result = await response.json();
        desc.value = result.enhanced_description;
        showToast("Experience enhanced!");
    } catch (err) {
        showToast(err.message, "error");
    } finally {
        btn.classList.remove("loading");
        btn.innerHTML = "&#9733; Enhance with AI";
    }
}

async function generateResume() {
    const data = collectFormData();
    if (!data.full_name || !data.email) {
        showToast("Name and email are required", "error");
        return;
    }

    try {
        const response = await apiRequest("/generate", data);
        const result = await response.json();
        currentResumeData = result.resume;
        renderPreview(currentResumeData);
        showToast("Resume generated!");
    } catch (err) {
        // If AI enhancement fails, use the raw data for preview
        currentResumeData = data;
        renderPreview(data);
        showToast("Preview generated (without AI enhancement)", "error");
    }
}

function renderPreview(data) {
    const preview = document.getElementById("resume-preview");

    let skillsHTML = "";
    if (data.skills && data.skills.length) {
        skillsHTML = `
            <div class="preview-section">
                <h3>Skills</h3>
                <p>${data.skills.join(" &bull; ")}</p>
            </div>
        `;
    }

    let expHTML = "";
    if (data.experience && data.experience.length) {
        expHTML = `
            <div class="preview-section">
                <h3>Experience</h3>
                ${data.experience
                    .map(
                        (exp) => `
                    <div class="preview-entry">
                        <div style="display:flex;justify-content:space-between;">
                            <strong>${exp.job_title || ""}</strong>
                            <span>${exp.start_date || ""} - ${exp.end_date || ""}</span>
                        </div>
                        <div style="color:var(--text-light)">${exp.company || ""}</div>
                        <p style="margin-top:0.3rem;white-space:pre-line">${exp.description || ""}</p>
                    </div>
                `
                    )
                    .join("")}
            </div>
        `;
    }

    let eduHTML = "";
    if (data.education && data.education.length) {
        eduHTML = `
            <div class="preview-section">
                <h3>Education</h3>
                ${data.education
                    .map(
                        (edu) => `
                    <div class="preview-entry">
                        <div style="display:flex;justify-content:space-between;">
                            <strong>${edu.degree || ""}</strong>
                            <span>${edu.graduation_date || ""}</span>
                        </div>
                        <div style="color:var(--text-light)">${edu.institution || ""}${edu.gpa ? " | GPA: " + edu.gpa : ""}</div>
                    </div>
                `
                    )
                    .join("")}
            </div>
        `;
    }

    preview.innerHTML = `
        <div class="resume-rendered">
            <h2 style="margin-bottom:0.2rem">${data.full_name}</h2>
            <p style="color:var(--text-light);margin-bottom:1rem">
                ${[data.email, data.phone, data.location].filter(Boolean).join(" | ")}
                ${data.linkedin ? '<br>' + data.linkedin : ""}
                ${data.website ? " | " + data.website : ""}
            </p>
            ${data.summary ? `<div class="preview-section"><h3>Summary</h3><p>${data.summary}</p></div>` : ""}
            ${skillsHTML}
            ${expHTML}
            ${eduHTML}
        </div>
    `;

    // Add scoped styles for the preview
    const style = document.createElement("style");
    style.textContent = `
        .resume-rendered h2 { font-size: 1.6rem; }
        .resume-rendered h3 { font-size: 1rem; color: var(--primary); border-bottom: 2px solid var(--primary); padding-bottom: 0.3rem; margin-bottom: 0.7rem; text-transform: uppercase; letter-spacing: 0.05em; }
        .preview-section { margin-bottom: 1.2rem; }
        .preview-entry { margin-bottom: 0.8rem; }
    `;
    preview.appendChild(style);
}

async function exportPDF() {
    if (!currentResumeData) {
        showToast("Generate a resume first", "error");
        return;
    }

    try {
        const template = document.getElementById("template-select").value;
        const response = await fetch("/api/export-pdf", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                resume: currentResumeData,
                template: template,
            }),
        });

        if (!response.ok) {
            const err = await response.json();
            throw new Error(err.error || "PDF export failed");
        }

        const blob = await response.blob();
        const url = URL.createObjectURL(blob);
        const a = document.createElement("a");
        a.href = url;
        a.download = "resume.pdf";
        a.click();
        URL.revokeObjectURL(url);
        showToast("PDF downloaded!");
    } catch (err) {
        showToast(err.message, "error");
    }
}

function updatePreview() {
    if (currentResumeData) {
        renderPreview(currentResumeData);
    }
}
