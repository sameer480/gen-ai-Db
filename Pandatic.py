from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_openai import OpenAI

from langchain_core.output_parsers import PydanticOutputParser
from openai import BaseModel

load_dotenv()

class LangChainSummary(BaseModel):
    topic: str
    summary: str


parser = PydanticOutputParser(pydantic_object=LangChainSummary)

prompt = PromptTemplate(
    input_variables=["topic"],
    template="Explain {topic} in one sentence and return as JSON with keys: {format_instructions}"
)
final_prompt = prompt.format(
    topic="LangChain",
    format_instructions=parser.get_format_instructions()
)


llm = OpenAI(temperature=0)
raw_output = llm.invoke(final_prompt)
print("Raw output:", raw_output)

# 5️⃣ Parse output into Pydantic model
structured = parser.parse(raw_output)
print("Structured output:", structured)
print("Access fields:", structured.topic, structured.summary)
