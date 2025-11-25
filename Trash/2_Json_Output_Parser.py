from langchain_community.llms import HuggingFacePipeline
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers.json import JsonOutputParser
from llm_manager import get_llm_instance
from transformers import pipeline

# Get LangChain LLM (should be a Runnable/LLM wrapper)
llm = get_llm_instance()

# Create a prompt template that makes the model output JSON
prompt = PromptTemplate(
    template="Extract important information from the following text and return JSON:\n\n{text}\n\nOutput:",
    input_variables=["text"]
)

# Use LangChain's JSON output parser
parser = JsonOutputParser()

# Sample input text
text = "John is 25 years old and lives in Paris."

# Generate prompt
formatted_prompt = prompt.format(text=text)

# Get model response: use .invoke(formatted_prompt) only if llm is a Runnable, else llm(formatted_prompt)
response = llm.invoke(formatted_prompt)

# If response is a list of dicts or has key "generated_text"
if isinstance(response, list):
    output_str = response[0].get("generated_text", response[0].get("text", str(response[0])))
elif isinstance(response, dict):
    output_str = response.get("generated_text", response.get("text", str(response)))
else:
    output_str = response

# Parse the result (should contain only JSON at the start)
parsed = parser.parse(output_str)
print(parsed)