# User Input
#     ↓
# Classifier Chain (positive / negative)
#     ↓
# IF positive → Generate a positive message.
# IF negative → Generate a negative message.
#     ↓
# Final Output

from llm_manager import get_llm_instance
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables.base import RunnableLambda
import re
import json

# 1. Prompt
prompt1 = PromptTemplate(
    template="""
        Determine the following {text} is positive or negative
        
        Required output structure
        {{
            "judgement":"positive or negative" 
        }}
    """,
    input_variables = ["text"]
)

prompt2 = PromptTemplate(
    template="Write a {judgement} sentence",
    input_variables=['judgement']
)

# 2. LLM
llm = get_llm_instance()

# 3. Output Parser
output_parser = StrOutputParser()

# Custom function

def regexExtraction(text):
    matches = re.findall(r"\{[^{}]*\}", text)

    final = matches[-1]
    json_result = json.loads(final)

    final = json_result['judgement']

    return final

# 4. Build Chain

chain = prompt1 | llm | output_parser | RunnableLambda(regexExtraction) | output_parser | prompt2 | llm | output_parser

# 5. Inference

# response = chain.invoke({"text":"I exercised today and feel great"})
response = chain.invoke({"text":"I feel tired and stressed."})

print(response)