# Step 1: User inputs a symptom (e.g., “headache”).
# Step 2: LLM generates possible common causes (non-medical diagnosis, general info).
# Step 3: LLM generates prevention steps
# Step 4: Final step generates a structured daily routine suggestion.

from llm_manager import get_llm_instance
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

# 1. Prompt
prompt1 = PromptTemplate(
    template="Someone is facing by {symptom}, now generate the possible common causes (non-medical diagnosis, general info).",
    input_variables = ['symptom']
)

prompt2 = PromptTemplate(
    template="These are the causes of the disease \n {causes}, give me the detailed prevention technique",
    input_variables = ['causes']
)

prompt3 = PromptTemplate(
    template="The prevention techniques are \n {prevention}. Now generates a structured daily routine suggestion.",
    input_variables = ['prevention']
)

# 2. LLM
llm = get_llm_instance()

# 3. Output Parser
output_parser = StrOutputParser()

# 4. Chain form

chain = prompt1 | llm | output_parser | prompt2 | llm | output_parser | prompt3 | llm | output_parser

# 5. Inference
response = chain.invoke({'symptom':"headache"})

print(response)