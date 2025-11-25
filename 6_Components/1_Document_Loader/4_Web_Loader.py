from llm_manager import get_llm_instance
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.document_loaders import WebBaseLoader
import re

# 1. Prmopt
prompt = PromptTemplate(
    template="Answer the following \n {question} from the following text \n {text}",
    input_variables=['question','text']
)

# 2. LLM
llm = get_llm_instance()

# 3. Parser
out_parser = StrOutputParser()

# 4. Chain Form
chain = prompt | llm | out_parser

# 5. Load Documents
loader = WebBaseLoader("https://www.startech.com.bd/msi-rtx-3060-ventus-2x-oc-12gb-graphics-card")
docs = loader.load()[0].page_content
clean_text = re.sub(r'\n\s*\n+', '\n', docs).strip()



# 6. Inference
response = chain.invoke({'question':"How many CUDA core in the card?",'text':clean_text})
print(response)

