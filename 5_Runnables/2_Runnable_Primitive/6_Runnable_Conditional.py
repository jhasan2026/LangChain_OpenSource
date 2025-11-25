from llm_manager import get_llm_instance
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables.base import RunnableLambda
from langchain_core.runnables.branch import RunnableBranch
import re
import json

# Prompt 1: classifier
prompt1 = PromptTemplate(
    template="""
        Determine the following '{text}' is about physics or biology

        Required output structure:
        {{
            "subject": "physics or biology"
        }}
    """,
    input_variables=["text"]
)

# Prompt 2: explanation generator
prompt2 = PromptTemplate(
    template="Write an mathematical explanation of this {subject} topic: {text}",
    input_variables=['subject', 'text']
)
prompt3 = PromptTemplate(
    template="Write an theoretical explanation of this {subject} topic: {text}",
    input_variables=['subject', 'text']
)

# 2. LLM
llm = get_llm_instance()

# 3. Output Parser
output_parser = StrOutputParser()


# 4. Custom Function
def regexExtraction(input_dict):
    text = input_dict['text']
    raw_output = input_dict['raw_output']

    matches = re.findall(r"\{[^{}]*\}", raw_output)
    json_result = json.loads(matches[-1])

    print("------------------------")
    print(json_result['subject'])
    print("------------------------")

    return {
        "subject": json_result['subject'],
        "text": text
    }

# 5. Chain form
chain = (
        {
            "raw_output": (prompt1 | llm | output_parser),
            "text": lambda x: x["text"]
        }
        | RunnableLambda(regexExtraction)
        | RunnableBranch(
            (lambda x: x['subject'] == 'physics', prompt2 | llm | output_parser),
            (prompt3 | llm | output_parser)
        )
)

# 6. Inference
response = chain.invoke({
    "text": "A photon is an elementary particle that is a quantum of the electromagnetic field, including light and other electromagnetic radiation like radio waves and X-rays"
})

print(response)
