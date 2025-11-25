from llm_manager import get_llm_instance
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers.structured import StructuredOutputParser, ResponseSchema

# Define schema
schema = [
    ResponseSchema(name="fact_1", description="Fact 1 about the topic"),
    ResponseSchema(name="fact_2", description="Fact 2 about the topic"),
    ResponseSchema(name="fact_3", description="Fact 3 about the topic"),
]

# Create parser
parser = StructuredOutputParser.from_response_schemas(schema)

# Prompt template
template = PromptTemplate(
    template="Give 3 fact about the {topic}\n{format_instruction}",
    input_variables=["topic"],
    partial_variables={"format_instruction": parser.get_format_instructions()},
)

# Invoke prompt
prompt = template.invoke({"topic": "black hole"})

print(prompt)