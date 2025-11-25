from llm_manager import get_llm_instance
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field

llm = get_llm_instance()

class Person(BaseModel):
    name: str = Field(description="Name of the person")
    age: int = Field(description="age of the person")
    city: str = Field(description='Name of the city the person belong to')

output_parser = PydanticOutputParser(pydantic_object = Person)

template = PromptTemplate(
    template="Generate a great person name, age and city of a {place} country \n {format_instruction}",
    input_variables =['place'],
    partial_variables = {'format_instruction': output_parser.get_format_instructions()}
)

prompt = template.invoke({'place':'Bangladeshi'})

response = llm.invoke(prompt)

result = output_parser.parse(response.content)

print(result)