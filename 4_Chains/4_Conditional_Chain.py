from llm_manager import get_llm_instance
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables.base import RunnableParallel
from langchain_core.runnables.branch import RunnableBranch
import re

# 1. Prompt Engineering
prompt1 = PromptTemplate(
    template="""
    Classify the sentiment as positive or negative of the following text \n {text}
    
    The required format should be:
    {{
        "sentiment":"positive or negative"
    }}
    """,
    input_variables=['text']
)

# 2. LLM Build

llm = get_llm_instance()

# 3. Output Perser
output_parser = StrOutputParser()

# 4. Chain Build
chain = prompt1 | llm | output_parser

# 5. Inference
response = chain.invoke({'text': "This is a terrible phone"})

matches = re.findall(r"\{[^{}]*\}", response)

sentiment = matches[-1]


