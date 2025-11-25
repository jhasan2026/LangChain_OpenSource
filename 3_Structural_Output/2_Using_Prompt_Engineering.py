from llm_manager import get_llm_instance
from langchain_core.prompts import PromptTemplate
import json
import re

llm = get_llm_instance()

prompt1 = PromptTemplate(
    template="""
Generate a great person name, age and city of a {place} country.
The output should be in this format:

{{
    "Name": "The most famous person",
    "Age": age of the person,
    "City": "City of that person"
}}
""",
    input_variables=["place"]
)

formatted_prompt = prompt1.format(place="Bangladesh")

response = llm.invoke(formatted_prompt)

raw = response.content

matches = re.findall(r"\{[^{}]*\}", raw)

final = matches[-1]

print(final)
print(type(final))

json_result = json.loads(final)

print(json_result['Name'])
print(json_result['Age'])
print(json_result['City'])
