from llm_manager import get_llm_instance

model = get_llm_instance()

response = model.invoke("The capital of Bangladesh?")

print(type(response.content))