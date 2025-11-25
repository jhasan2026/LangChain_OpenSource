from llm_manager import get_llm_instance
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.document_loaders import TextLoader

# 1. Prmopt
prompt = PromptTemplate(
    template="Write a summary of the poem \n {poem}",
    input_variables=['poem']
)

# 2. LLM
llm = get_llm_instance()

# 3. Parser
out_parser = StrOutputParser()

# 4. Chain Form
chain = prompt | llm | out_parser

# 5. Load Documents
loader = TextLoader("cricket.txt", encoding='utf-8')
docs = loader.load()[0].page_content

# 6. Inference
response = chain.invoke({'poem':docs})

print(response)



