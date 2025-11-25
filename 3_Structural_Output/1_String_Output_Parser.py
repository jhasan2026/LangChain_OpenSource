from llm_manager import get_llm_instance
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Task: First generate a detailed report and summarize it

# 1. LLM
llm = get_llm_instance()

# 2. Prompt Engineering
prompt1 = PromptTemplate(
    template='Write a detailed report about the {topic}',
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template='Write a 5 line summary of the {report}',
    input_variables=['report']
)

# 4. Parser
parser = StrOutputParser()

# 5. Chain
chain = prompt1 | llm | parser | prompt2 | llm | parser

# 6. Inference
response = chain.invoke({
    'topic':'The 2nd world war'
})

print(response)