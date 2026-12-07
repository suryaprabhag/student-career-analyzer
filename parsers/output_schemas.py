from typing import Literal

from pydantic import BaseModel, Field


class SkillGap(BaseModel):
    skill: str
    evidence_status: Literal[
        "Demonstrated in project",
        "Self-reported only",
        "Not mentioned",
    ]
    evidence: str
    recommendation: str


class SkillGapAnalysis(BaseModel):
    target_role: str
    skill_gaps: list[SkillGap] = Field(min_length=3, max_length=3)


class CareerRecommendation(BaseModel):
    job_title: str
    reason: str
    relevant_skills: list[str]
    missing_skills: list[str]
    suggested_preparation: str


class CareerRecommendations(BaseModel):
    target_role: str
    recommended_roles: list[CareerRecommendation] = Field(
        min_length=1,
        max_length=2,
    )


class ReadinessCategory(BaseModel):
    level: Literal[1, 2, 3, 4] | None
    evidence: str


class ReadinessAssessment(BaseModel):
    technical_skills: ReadinessCategory
    project_experience: ReadinessCategory
    problem_solving: ReadinessCategory
    communication_and_interview: ReadinessCategory
    resume_and_portfolio: ReadinessCategory


class RoadmapWeek(BaseModel):
    focus_skill: str
    learning_goal: str
    practice_task: str
    deliverable: str


class LearningRoadmap(BaseModel):
    target_role: str
    weeks: list[RoadmapWeek] = Field(min_length=4, max_length=4)


class InterviewItem(BaseModel):
    topic: str
    prompt: str
    answer_checkpoints: list[str] = Field(min_length=2, max_length=3)


class InterviewPreparation(BaseModel):
    target_role: str
    technical_questions: list[InterviewItem] = Field(
        min_length=2,
        max_length=2,
    )
    practical_exercise: InterviewItem
    project_question: InterviewItem
    hr_question: InterviewItem