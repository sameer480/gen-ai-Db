from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful interview tutor"),
    ("human", "Explain {topic} in one sentence")
])

chat = ChatOpenAI()

messages = prompt.format_messages(topic="LangChain")
response = chat.invoke(messages)

print(response.content)
