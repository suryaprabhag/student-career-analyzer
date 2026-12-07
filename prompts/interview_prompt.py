from langchain_core.prompts import ChatPromptTemplate

from prompts.profile_prompt import SYSTEM_MESSAGE

interview_prompt = ChatPromptTemplate.from_messages([
    ("system", SYSTEM_MESSAGE),
    ("human", """
Student profile:
{student_profile}

Target role:
{target_role}

Skill assessment:
{skill_assessment}

Prepare two technical questions, one hands-on coding exercise, one project
discussion question, and one HR behavioral question for the entry-level role.

For the HR question, ask about teamwork, learning from feedback, or handling
a challenge. Include answer checkpoints that guide the student to explain
the situation, their actions, and the result using a real example.

Give the practical exercise all required inputs, such as table names
and columns. If asking the student to aggregate by person or customer,
use the unique ID so duplicate names remain separate.

Use a project described in the profile for the discussion question.
If there is no project, clearly label the scenario as hypothetical.
Ask what the student actually did. Mark suggested techniques as examples.

Give two or three answer checkpoints for each item.

{format_instructions}
"""),
])