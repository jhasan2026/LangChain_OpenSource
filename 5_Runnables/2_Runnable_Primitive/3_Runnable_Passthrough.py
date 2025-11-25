# Step 1: User inputs a symptom (e.g., “headache”).
# Step 2: LLM generates possible common causes (non-medical diagnosis, general info).
# Step 3: LLM generates prevention steps
# Step 4: Final step generates a structured daily routine suggestion.

from llm_manager import get_llm_instance
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables.base import RunnableParallel
from langchain_core.runnables.passthrough import RunnablePassthrough

# 1. Prompt
prompt1 = PromptTemplate(
    template="Someone is facing by {symptom}, now generate the possible common causes (non-medical diagnosis, general info).",
    input_variables = ['symptom']
)

prompt2 = PromptTemplate(
    template="These are the causes of the disease \n {causes}, give me the detailed prevention technique",
    input_variables = ['causes']
)

# 2. LLM
llm = get_llm_instance()

# 3. Output Parser
output_parser = StrOutputParser()

# 4. Chain form

cause_prevention_return_chain = RunnableParallel({
    "cause": RunnablePassthrough(),
    "text" : prompt2 | llm | output_parser
})

chain = prompt1 | llm | output_parser | cause_prevention_return_chain

# 5. Inference
response = chain.invoke({'symptom':"headache"})

print(response)