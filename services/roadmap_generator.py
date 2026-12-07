from parsers.output_schemas import LearningRoadmap
from prompts.roadmap_prompt import roadmap_prompt
from services.profile_analyzer import run_structured


def generate_roadmap(
    model,
    target_role: str,
    skill_assessment: str,
    career_recommendations: str,
) -> LearningRoadmap:
    return run_structured(
        model,
        roadmap_prompt,
        LearningRoadmap,
        {
            "target_role": target_role,
            "skill_assessment": skill_assessment,
            "career_recommendations": career_recommendations,
        },
    )