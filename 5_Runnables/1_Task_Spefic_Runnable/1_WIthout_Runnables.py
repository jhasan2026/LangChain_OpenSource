import random

# 1. Prompt
class FakePromptTemplate:
    def __init__(self, templates, input_variables):
        self.templates = templates
        self.input_variables = input_variables

    def format(self, input_dict):
        return self.templates.format(**input_dict)


template = FakePromptTemplate(
    templates = 'Write a {length} poem about {topic}',
    input_variables=['length','topic']
)

prompt = template.format({'length':'short', 'topic':'Bangladesh'})

# 2. LLM
class FakeLLM:
    def __init__(self):
        print("LLM Created")

    def predict(self, prompt):
        response_list = [
            'Dhaka is the capital of Bangladesh',
            'Laliga is a football league',
            'AI stands for Artificial Intelligence'
        ]
        return {"response": random.choice(response_list)}

llm = FakeLLM()

# 3. Chain

class FakeLLMChain:
    def __init__(self, prompt, llm):
        self.llm = llm
        self.prompt = prompt

    def run(self, input_dist):
        template_to_prompt = self.prompt.format(input_dist)
        result = self.llm.predict(template_to_prompt)
        return result['response']

chain = FakeLLMChain(prompt, llm)

print(chain.run({'length':'short','topic':"Bangladesh"}))
