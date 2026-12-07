from langchain_core.prompts import ChatPromptTemplate

from prompts.profile_prompt import SYSTEM_MESSAGE

skill_gap_prompt = ChatPromptTemplate.from_messages([
    ("system", SYSTEM_MESSAGE),
    ("human", """
Student profile:
{student_profile}

Target role:
{target_role}

Assess exactly three important skills for this entry-level role.
Use one evidence status per skill:

- Demonstrated in project: the project explicitly shows use of the skill.
- Self-reported only: the profile lists the skill without a project example.
- Not mentioned: the profile contains no evidence of the skill.

Explain the evidence and give one practical next step for each skill.
Use the supplied target role in the output.

{format_instructions}
"""),
])