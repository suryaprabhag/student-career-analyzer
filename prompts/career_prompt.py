from langchain_core.prompts import ChatPromptTemplate

from prompts.profile_prompt import SYSTEM_MESSAGE

career_recommendation_prompt = ChatPromptTemplate.from_messages([
    ("system", SYSTEM_MESSAGE),
    ("human", """
Student profile:
{student_profile}

Target role:
{target_role}

Skill assessment:
{skill_assessment}

Recommend one or two suitable entry-level roles. Explain why each role
fits the supplied evidence. List relevant skills, skills to learn or
demonstrate, and one specific preparation activity per role.
Use the supplied target role in the output.

{format_instructions}
"""),
])

readiness_prompt = ChatPromptTemplate.from_messages([
    ("system", SYSTEM_MESSAGE),
    ("human", """
Student profile:
{student_profile}

Target role:
{target_role}

Assess each of the five categories using only evidence in the profile.

1 = A relevant claim without a concrete example.
2 = A concrete example with limited detail.
3 = A relevant example that describes the student's actions in detail.
4 = Detailed evidence with a clear result or supporting artifact.
null = Insufficient evidence to assess the category.

For each category, cite the evidence or explain what is missing.
Assess problem solving, communication and interview preparation,
and resume and portfolio using evidence specific to each category.
A brief project description alone does not establish those abilities.

{format_instructions}
"""),
])