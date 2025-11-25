from llm_manager import get_llm_instance
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
import json

llm = get_llm_instance()

chat_history = []
with open("chat_history.txt") as f:
    for line in f:
        line = line.strip()
        if line:  # skip empty lines
            chat_history.append(json.loads(line))


prompt = ChatPromptTemplate.from_messages([
    ('system', 'You are a {domain} expert'),
    MessagesPlaceholder(variable_name='chat_history'),
    ('human', 'Explain in simple terms, what is {topic}?')
])

chain = prompt | llm

response = chain.invoke({
    'domain': 'GenAI',
    'chat_history': chat_history,
    'topic': 'Hallucination'
})

print(response)
