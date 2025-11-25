from llm_manager import get_llm_instance
from langchain_core.prompts import load_prompt

prompt = load_prompt('template.json')

llm = get_llm_instance()

chain = prompt | llm

result = chain.invoke({
    'paper_input': 'Attention is all you need',
    'style_input': 'Technical',
    'length_input': 'Short'
})

print(result.content)