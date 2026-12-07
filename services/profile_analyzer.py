from langchain_core.output_parsers import PydanticOutputParser, StrOutputParser

from parsers.output_schemas import SkillGapAnalysis
from prompts.profile_prompt import profile_summary_prompt
from prompts.skill_prompt import skill_gap_prompt
from langchain_core.exceptions import OutputParserException


def run_structured(model, prompt, schema, inputs):
    parser = PydanticOutputParser(pydantic_object=schema)
    format_instructions = parser.get_format_instructions()

    chain = prompt.partial(
        format_instructions=format_instructions
    ) | model | parser

    try:
        return chain.invoke(inputs)
    except OutputParserException:
        retry_chain = prompt.partial(
            format_instructions=(
                f"{format_instructions}\n\n"
                "Return only a JSON object that matches the schema. "
                "Include all required fields, use the exact allowed values, "
                "and follow the required number of items in each list."
            )
        ) | model | parser

        try:
            return retry_chain.invoke(inputs)
        except OutputParserException as error:
            raise OutputParserException(
                f"{schema.__name__} returned an invalid response after two attempts."
            ) from error


def analyze_profile(model, inputs: dict) -> tuple[str, SkillGapAnalysis]:
    summary_chain = profile_summary_prompt | model | StrOutputParser()
    summary = summary_chain.invoke(inputs)

    skills = run_structured(
        model,
        skill_gap_prompt,
        SkillGapAnalysis,
        inputs,
    )

    return summary, skills