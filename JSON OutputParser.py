from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_openai import OpenAI

load_dotenv()
prompt = PromptTemplate(
    input_variables=["topic"],
    template="Explain {topic} in a single sentence and return as JSON with key 'explanation'"
)

llm = OpenAI(temperature=0)


raw_output = llm.invoke(prompt.format(topic="LangChain"))
print("Raw output:", raw_output)


import json
structured = json.loads(raw_output)
print("Structured output:", structured)
print("Explanation:", structured["explanation"])