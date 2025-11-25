# LLM 1 → Generate a list of lifestyle tips
# LLM 2 → Generate nutrition advice
# LLM 3 → Generate risk indicators for common conditions


from llm_manager import get_llm_instance
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables.base import RunnableParallel

# 1. Prompt
prompt1 = PromptTemplate(
    template="This is the disease \n {disease} \n now generate a list of lifestyle tips",
    input_variables=['disease']
)
prompt2 = PromptTemplate(
    template="This is the disease \n {disease} \n now generate nutrition advices",
    input_variables=['disease']
)
prompt3 = PromptTemplate(
    template="This is the disease \n {disease} \n now generate  risk indicators for common conditions",
    input_variables=['disease']
)

prompt4 = PromptTemplate(
    template="Summarize the above lifestyle tips \n {tips} \n nutrition advices \n {advices} \n risk indicators \n {risks} \n ",
    input_variables=['tips','advices','risks']
)

# 2. LLM
llm = get_llm_instance()

# 3. Parser
output_parser = StrOutputParser()

# 4. Chain form
parallel_chain = RunnableParallel({
    'tips': prompt1 | llm | output_parser,
    'advices': prompt2 | llm | output_parser,
    'risks': prompt3 | llm | output_parser
})

chain = parallel_chain | prompt4 | llm | output_parser


# 5. Inference
response = chain.invoke({"disease":"Type 2 diabetes"})

print(response)