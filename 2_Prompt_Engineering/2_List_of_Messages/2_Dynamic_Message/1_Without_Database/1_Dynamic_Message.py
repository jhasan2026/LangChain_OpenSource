from llm_manager import get_llm_instance
from langchain_core.prompts import ChatPromptTemplate

llm = get_llm_instance()

prompt = ChatPromptTemplate.from_messages([
    ('system', 'You are a {domain} expert'),
    ('human', 'Explain in simple terms, what is {topic}?')
])

chain = prompt | llm

response = chain.invoke({
    'domain': 'GenAI',
    'topic': 'Hallucination'
})

print(response)
