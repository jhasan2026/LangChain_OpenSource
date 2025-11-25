import random
from abc import ABC, abstractmethod

class Runnable(ABC):
    @abstractmethod
    def invoke(self, input_data):
        pass

# 1. Prompt
class FakePromptTemplate(Runnable):
    def __init__(self, template, input_variables):
        self.template = template
        self.input_variables = input_variables

    def invoke(self, input_dict):
        return self.template.format(**input_dict)


template1 = FakePromptTemplate(
    template='Write a joke about {topic}',
    input_variables=['topic']
)

template2 = FakePromptTemplate(
    template='Explain the following {response}',
    input_variables=['response']
)

# 2. LLM
class FakeLLM:
    def __init__(self):
        print("LLM Created")

    def invoke(self, prompt):
        response_list = [
            'Dhaka is the capital of Bangladesh',
            'Laliga is a football league',
            'AI stands for Artificial Intelligence'
        ]
        return {"response": random.choice(response_list)}

llm = FakeLLM()


# 3. Output Parser
class FakeStrOutputParser(Runnable):
    def __init__(self):
        pass
    def invoke(self, input_data):
        return input_data['response']

output_parser = FakeStrOutputParser()


# 4. Chain
class RunnableConnector(Runnable):
    def __init__(self, runnable_list):
        self.runnable_list = runnable_list

    def invoke(self, input_data):
        for runnable in self.runnable_list:
            input_data = runnable.invoke(input_data)

        return input_data


chain1 = RunnableConnector([template1, llm])
chain2 = RunnableConnector([template2, llm, output_parser])

final_chain = RunnableConnector([chain1, chain2])


print(final_chain.invoke({"topic":"cricket"}))