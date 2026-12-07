import streamlit as st
from groq import APIError
from langchain_core.exceptions import OutputParserException

from services.career_analyzer import analyze_student
from utils.validators import validate_required_fields
import re

st.set_page_config(
    page_title="Student Career & Placement Readiness Analyzer",
    layout="wide",
)

PAGES = (
    "Home",
    "Student Profile",
    "Analysis Dashboard",
    "Learning Roadmap",
    "Interview Preparation",
)

st.session_state.setdefault("page", "Home")
st.session_state.setdefault("profile", {})


def go_to(page: str) -> None:
    st.session_state["page"] = page


for page in PAGES:
    st.sidebar.button(
        page,
        on_click=go_to,
        args=(page,),
        disabled=st.session_state["page"] == page,
    )


def show_home() -> None:
    st.title("Student Career & Placement Readiness Analyzer")
    st.write(
        "Enter your academic background, skills, and projects to explore "
        "how your experience aligns with your target role."
    )

    st.subheader("Main features")
    st.markdown(
        """
        - Review your strengths, skill gaps, and placement readiness.
        - Explore entry-level roles suited to your profile.
        - Get a four-week learning roadmap.
        - Practice technical, coding, project, and HR interview questions.
        """
    )
    st.button(
        "Start Analysis",
        type="primary",
        on_click=go_to,
        args=("Student Profile",),
    )


def show_profile() -> None:
    st.title("Student Profile")
    saved = st.session_state["profile"]

    score_scales = {
        "Percentage (0–100)": 100.0,
        "CGPA (0–10)": 10.0,
        "GPA (0–4)": 4.0,
    }
    career_domains = [
        "Data Analytics",
        "Data Science",
        "Machine Learning",
        "Artificial Intelligence",
        "Business Intelligence",
        "Data Engineering",
        "Software Development",
        "Other",
    ]

    programming_options = ["Python", "SQL", "Java", "JavaScript", "C++", "R"]
    technical_options = [
        "Pandas", "NumPy", "Excel", "Power BI", "Tableau",
        "Statistics", "Machine Learning", "Deep Learning", "scikit-learn",
    ]

    saved_programming = saved.get("programming_skills", [])
    saved_technical = saved.get("technical_skills", [])
    saved_scale = saved.get("score_scale", "CGPA (0–10)")
    saved_interest = saved.get("career_interest", "Data Analytics")

    with st.form("student_profile"):
        st.subheader("1. Personal and academic details")

        left, right = st.columns(2)
        name = left.text_input("Student name", value=saved.get("name", ""))
        email = right.text_input("Email (optional)", value=saved.get("email", ""))

        left, right = st.columns(2)
        qualification = left.text_input(
            "Qualification", value=saved.get("qualification", ""),
            placeholder="B.Tech",
        )
        branch = right.text_input(
            "Branch (optional)", value=saved.get("branch", ""),
            placeholder="Computer Science",
        )

        year_col, score_col, scale_col = st.columns(3)
        graduation_year = year_col.number_input(
            "Graduation year (optional)",
            min_value=1900,
            max_value=2100,
            value=saved.get("graduation_year"),
            step=1,
            placeholder="2026",
        )
        academic_score = score_col.number_input(
            "Academic score (optional)",
            min_value=0.0,
            max_value=100.0,
            value=saved.get("academic_score"),
            step=0.1,
            format="%.2f",
            placeholder="8.10",
        )
        score_scale = scale_col.selectbox(
            "Score scale",
            list(score_scales),
            index=list(score_scales).index(saved_scale),
        )

        st.subheader("2. Technical skills")
        left, right = st.columns(2)
        programming_skills = left.multiselect(
            "Programming skills",
            options=list(dict.fromkeys(programming_options + saved_programming)),
            default=saved_programming,
            accept_new_options=True,
        )
        technical_skills = right.multiselect(
            "Technical skills",
            options=list(dict.fromkeys(technical_options + saved_technical)),
            default=saved_technical,
            accept_new_options=True,
        )

        st.subheader("3. Project experience")
        projects = st.text_area(
            "Projects and contributions",
            value=saved.get("projects", ""),
            placeholder="Include the project name, tools used, and what you did.",
        )
        internship = st.text_area(
            "Internship experience (optional)",
            value=saved.get("internship", ""),
        )
        certifications = st.text_area(
            "Certifications (optional)",
            value=saved.get("certifications", ""),
        )

        st.subheader("4. Career preferences")
        left, right = st.columns(2)
        career_interest = left.selectbox(
            "Career interest",
            career_domains,
            index=career_domains.index(saved_interest),
        )
        target_role = right.text_input(
            "Preferred job role",
            value=saved.get("target_role", "Data Analyst"),
            placeholder="Junior Data Scientist",
        )

        submitted = st.form_submit_button("Analyze Profile", type="primary")

    if not submitted:
        previous_error = st.session_state.get("analysis_error")
        if previous_error:
            st.error(previous_error)
        return

    try:
        validate_required_fields(
            **{
                "student name": name,
                "qualification": qualification,
                "preferred job role": target_role,
            }
        )
    except ValueError as error:
        st.warning(str(error))
        return

    if not (programming_skills or technical_skills):
        st.warning("Add at least one programming or technical skill.")
        return

    email = email.strip()
    if email and not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        st.warning("Enter a valid email address or leave the field blank.")
        return

    maximum_score = score_scales[score_scale]
    if academic_score is not None and academic_score > maximum_score:
        st.warning(f"Enter an academic score between 0 and {maximum_score:g}.")
        return

    profile = {
        "name": name.strip(),
        "email": email,
        "qualification": qualification.strip(),
        "branch": branch.strip(),
        "graduation_year": graduation_year,
        "academic_score": academic_score,
        "score_scale": score_scale,
        "academic_score_display": (
            f"{academic_score:g}%" if academic_score is not None and maximum_score == 100
            else f"{academic_score:g}/{maximum_score:g}" if academic_score is not None
            else ""
        ),
        "programming_skills": programming_skills,
        "technical_skills": technical_skills,
        "projects": projects.strip(),
        "internship": internship.strip(),
        "certifications": certifications.strip(),
        "career_interest": career_interest,
        "target_role": target_role.strip(),
    }

    st.session_state["profile"] = profile
    st.session_state.pop("career_report", None)
    st.session_state.pop("analysis_error", None)

    profile_text = "\n".join([
        f"Qualification: {profile['qualification']}",
        f"Branch: {profile['branch'] or 'Not provided'}",
        f"Graduation year: {graduation_year or 'Not provided'}",
        f"Academic score: {profile['academic_score_display'] or 'Not provided'}",
        f"Programming skills: {', '.join(programming_skills) or 'Not provided'}",
        f"Technical skills: {', '.join(technical_skills) or 'Not provided'}",
        f"Projects: {profile['projects'] or 'Not provided'}",
        f"Internship experience: {profile['internship'] or 'Not provided'}",
        f"Certifications: {profile['certifications'] or 'Not provided'}",
        f"Career interest: {career_interest}",
        f"Preferred job role: {profile['target_role']}",
    ])

    try:
        with st.spinner("Analyzing your profile…"):
            report = analyze_student(profile_text, profile["target_role"])

    except OutputParserException:
        message = "The model returned a report section the app could not read."

    except APIError as error:
        status = getattr(error, "status_code", None)

        if status == 401:
            message = "Groq authentication failed (401). Check GROQ_API_KEY in .env."
        elif status == 429:
            retry_after = error.response.headers.get("retry-after")
            message = (
                f"Groq rate limit reached (429). Try again after {retry_after} seconds."
                if retry_after
                else "Groq rate limit reached (429). Wait for your usage limit to reset."
            )
        elif status is not None:
            message = f"Groq rejected the request (HTTP {status})."
        else:
            message = f"Groq request failed ({type(error).__name__})."

    except ValueError as error:
        message = str(error)

    else:
        st.session_state["career_report"] = report
        go_to("Analysis Dashboard")
        st.rerun()
        return

    st.session_state["analysis_error"] = message
    st.error(message)


def show_dashboard(report: dict) -> None:
    profile = st.session_state.get("profile", {})

    st.subheader("Profile Summary")
    profile_fields = [
        ("Student name", profile.get("name")),
        ("Qualification", profile.get("qualification")),
        ("Branch", profile.get("branch")),
        ("Graduation year", profile.get("graduation_year")),
        ("Academic score", profile.get("academic_score_display")),
        ("Programming skills", ", ".join(profile.get("programming_skills", []))),
        ("Technical skills", ", ".join(profile.get("technical_skills", []))),
        ("Projects and contributions", profile.get("projects")),
        ("Internship experience", profile.get("internship")),
        ("Certifications", profile.get("certifications")),
        ("Career interest", profile.get("career_interest")),
        ("Preferred job role", report["target_role"]),
    ]
    st.table([
        {"Field": label, "Information": value or "Not provided"}
        for label, value in profile_fields
    ])

    st.subheader("Career Readiness Report")

    st.markdown("**Student summary**")
    st.write(report["summary"])

    readiness = report["readiness"]
    score = readiness["score"]
    coverage = readiness["rubric_coverage"]

    st.markdown("**Placement readiness**")
    if score is None:
        st.markdown("- **Readiness score:** Insufficient evidence")
    else:
        label = "Readiness score" if coverage == 100 else "Partial readiness score"
        st.markdown(f"- **{label}:** {score:.1f}/100")
    st.markdown(f"- **Rubric coverage:** {coverage}%")
    st.caption("Educational self-assessment based on the evidence provided.")

    with st.expander("View readiness breakdown"):
        for field, category in readiness["categories"].items():
            label = field.replace("_", " ").capitalize()
            level = category["level"]
            status = (
                "Insufficient evidence" if level is None else f"Level {level}/4"
            )
            st.markdown(f"- **{label}:** {status}. {category['evidence']}")

    skills = report["skill_assessment"]["skill_gaps"]
    strengths = [
        skill for skill in skills
        if skill["evidence_status"] == "Demonstrated in project"
    ]

    st.markdown("**Identified strengths**")
    if strengths:
        for skill in strengths:
            st.markdown(f"- **{skill['skill']}:** {skill['evidence']}")
    else:
        st.markdown("- No project evidence was identified for the assessed skills.")

    st.markdown("**Areas for improvement**")
    for skill in skills:
        st.markdown(
            f"- **{skill['skill']}** ({skill['evidence_status']}): "
            f"{skill['recommendation']}"
        )

    roles = report["career_recommendations"]["recommended_roles"]

    st.markdown("**Career recommendations**")
    for role in roles:
        st.markdown(f"- **{role['job_title']}:** {role['reason']}")

        if role["relevant_skills"]:
            st.markdown(
                f"  - **Relevant skills:** {', '.join(role['relevant_skills'])}"
            )

        if role["missing_skills"]:
            st.markdown(
                f"  - **Skills to develop:** {', '.join(role['missing_skills'])}"
            )

    st.markdown("**Recommended preparation**")
    for role in roles:
        st.markdown(
            f"- **{role['job_title']}:** {role['suggested_preparation']}"
        )


def show_roadmap(report: dict) -> None:
    st.write(f"Four-week plan for {report['target_role']}")

    weeks = report["learning_roadmap"]["weeks"]
    for week_number, week in enumerate(weeks, start=1):
        with st.container(border=True):
            st.subheader(f"Week {week_number} · {week['focus_skill']}")
            st.write(f"**Goal** — {week['learning_goal']}")
            st.write(f"**Practice** — {week['practice_task']}")
            st.write(f"**Deliverable** — {week['deliverable']}")


def show_interview(report: dict) -> None:
    prep = report["interview_preparation"]
    hr_question = prep.get("hr_question")

    sections = [
        ("Technical interview questions", prep["technical_questions"]),
        ("Coding practice", [prep["practical_exercise"]]),
        ("Project explanation", [prep["project_question"]]),
        ("HR interview preparation", [hr_question] if hr_question else []),
    ]

    for section, items in sections:
        st.subheader(section)

        if not items:
            st.info(
                "This report does not include an HR question. "
                "Generate a new report with the updated interview schema and prompt."
            )
            continue

        for item in items:
            st.write(f"**{item['topic']}**")
            st.write(item["prompt"])

            with st.expander("Show answer checkpoints"):
                for checkpoint in item["answer_checkpoints"]:
                    st.write(f"• {checkpoint}")


current_page = st.session_state["page"]

if current_page == "Home":
    show_home()

elif current_page == "Student Profile":
    show_profile()

else:
    st.title(current_page)
    report = st.session_state.get("career_report")

    if report is None:
        error_message = st.session_state.get("analysis_error")

        if error_message:
            st.error(f"Report generation stopped. {error_message}")
        else:
            st.info(
                "No report is available. Open Student Profile and click Analyze Profile."
            )

        st.button(
            "Open Student Profile",
            on_click=go_to,
            args=("Student Profile",),
        )

    elif current_page == "Analysis Dashboard":
        show_dashboard(report)

    elif current_page == "Learning Roadmap":
        show_roadmap(report)

    elif current_page == "Interview Preparation":
        show_interview(report)