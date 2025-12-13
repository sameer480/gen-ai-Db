from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_openai import OpenAI

load_dotenv()

prompt = PromptTemplate(
    input_variables=["topic"],
    template="Explain {topic} in one sentence"
)

llm = OpenAI()

final_prompt = prompt.format(topic="LangChain")
print(llm.invoke(final_prompt))
