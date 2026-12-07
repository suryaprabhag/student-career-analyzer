from models.llm_config import get_chat_model
from parsers.output_schemas import (
    CareerRecommendations,
    InterviewPreparation,
    ReadinessAssessment,
)
from prompts.career_prompt import (
    career_recommendation_prompt,
    readiness_prompt,
)
from prompts.interview_prompt import interview_prompt
from services.profile_analyzer import analyze_profile, run_structured
from services.roadmap_generator import generate_roadmap
from utils.validators import validate_required_fields

READINESS_WEIGHTS = {
    "technical_skills": 30,
    "project_experience": 25,
    "problem_solving": 15,
    "communication_and_interview": 15,
    "resume_and_portfolio": 15,
}


def calculate_readiness(assessment: ReadinessAssessment) -> dict:
    assessed_weight = 0
    earned_points = 0.0

    for field_name, weight in READINESS_WEIGHTS.items():
        category = getattr(assessment, field_name)

        if category.level is not None:
            assessed_weight += weight
            earned_points += weight * category.level / 4

    score = (
        round(100 * earned_points / assessed_weight, 1)
        if assessed_weight
        else None
    )

    return {
        "score": score,
        "rubric_coverage": assessed_weight,
        "categories": assessment.model_dump(),
    }


def analyze_student(student_profile: str, target_role: str) -> dict:
    validate_required_fields(
        **{"student profile": student_profile, "target role": target_role}
    )

    profile_inputs = {
        "student_profile": student_profile.strip(),
        "target_role": target_role.strip(),
    }

    model = get_chat_model()
    summary, skills = analyze_profile(model, profile_inputs)

    skill_inputs = {
        **profile_inputs,
        "skill_assessment": skills.model_dump_json(),
    }

    career = run_structured(
        model,
        career_recommendation_prompt,
        CareerRecommendations,
        skill_inputs,
    )

    roadmap = generate_roadmap(
        model,
        profile_inputs["target_role"],
        skill_inputs["skill_assessment"],
        career.model_dump_json(),
    )

    readiness = run_structured(
        model,
        readiness_prompt,
        ReadinessAssessment,
        profile_inputs,
    )

    interview = run_structured(
        model,
        interview_prompt,
        InterviewPreparation,
        skill_inputs,
    )

    return {
        "target_role": profile_inputs["target_role"],
        "summary": summary,
        "skill_assessment": skills.model_dump(),
        "career_recommendations": career.model_dump(),
        "learning_roadmap": roadmap.model_dump(),
        "readiness": calculate_readiness(readiness),
        "interview_preparation": interview.model_dump(),
    }