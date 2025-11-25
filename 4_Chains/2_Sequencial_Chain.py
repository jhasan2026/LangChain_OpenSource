from llm_manager import get_llm_instance
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

# 1. Prompt Engineering
prompt1 = PromptTemplate(
    template = "Write a detailed report on the {topic}",
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template = "Write a 5 line summary of the {text}",
    input_variables=['text']
)

# 2. Model Building
llm = get_llm_instance()

# 3. Output Parser
output_parser = StrOutputParser()

# 4. Develop Chain
chain = prompt1 | llm | output_parser | prompt2 | llm | output_parser

# 5. Inference
response = chain.invoke({'topic': "World war I"})

print(response)

chain.get_graph().print_ascii()