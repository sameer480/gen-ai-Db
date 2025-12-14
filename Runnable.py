from langchain_openai import OpenAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
load_dotenv()
llm = OpenAI()

prompt = PromptTemplate(
    input_variables=["topic"],
    template="Explain {topic} in one sentence"
)

chain = prompt | llm

output = chain.invoke({"topic": "LangChain"})
print(output)
