from llm_manager import get_llm_instance
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

# 1. Prompt Engineering
prompt = PromptTemplate(
    template = "Write 5 most interesting facts of the {topic}",
    input_variables=['topic']
)

# 2. Model Building
llm = get_llm_instance()

# 3. Output Parser
output_parser = StrOutputParser()

# 4. Develop Chain
chain = prompt | llm | output_parser

# 5. Inference
response = chain.invoke({'topic': "World war I"})

print(response)

chain.get_graph().print_ascii()