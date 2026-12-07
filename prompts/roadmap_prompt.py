from langchain_core.prompts import ChatPromptTemplate

from prompts.profile_prompt import SYSTEM_MESSAGE

roadmap_prompt = ChatPromptTemplate.from_messages([
    ("system", SYSTEM_MESSAGE),
    ("human", """
Target role:
{target_role}

Skill assessment:
{skill_assessment}

Career recommendations:
{career_recommendations}

Create a four-week plan for the supplied target role.
Prioritize skills that need practice or stronger evidence.
Give each week a focus skill, learning goal, hands-on task, and
portfolio deliverable. Reuse a dataset across weeks where practical.
If no dataset is supplied, ask the student to choose one.
Make paid tools and public publishing optional.

{format_instructions}
"""),
])