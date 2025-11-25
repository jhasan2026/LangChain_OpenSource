from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser  # ✅ use langchain_core
from pydantic import BaseModel, Field
import os
from llm_manager import get_llm_instance



model = get_llm_instance()

# Define schema

class Person(BaseModel):
    name: str = Field(description="Name of the person")
    age: int = Field(gt=18, description="Age of the person")
    city: str = Field(description="Name of the city the person belongs to")


# Create parser
parser = PydanticOutputParser(pydantic_object=Person)

# Prompt with parser instructions
template = PromptTemplate(
    template=(
        "Generate a fictional {place} person.\n"
        "Return ONLY valid JSON that matches this structure:\n"
        "{{\"name\": string, \"age\": integer (>18), \"city\": string}}\n\n"
        "{format_instructions}"
    ),
    input_variables=['place'],
    partial_variables={'format_instructions': parser.get_format_instructions()}
)


prompt = template.format(place="Bangladeshi")

# Run model
result = model.invoke(prompt)

# Parse output
final_result = parser.invoke(result.content)

print(final_result)
