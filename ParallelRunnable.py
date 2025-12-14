from langchain_core.runnables import RunnableParallel
from langchain_openai import OpenAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
load_dotenv()

llm = OpenAI()
prompt = PromptTemplate.from_template("Tell me a joke about {topic}")

chain = RunnableParallel(
    short=prompt | llm,
    long=prompt | llm
)

result = chain.invoke({"topic": "LangChain"})
print(result)
