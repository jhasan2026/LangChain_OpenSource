from llm_manager import get_llm_instance
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

llm = get_llm_instance()

chat_history = [
    SystemMessage(content="You are a professional researcher")
]

while True:
    user_input = input("You: ")
    if user_input.lower() == 'exit':
        break

    chat_history.append(HumanMessage(content=user_input))

    result = llm.invoke(chat_history)
    chat_history.append(AIMessage(content=result.content))
    print("AI: ",result.content)

print(chat_history)