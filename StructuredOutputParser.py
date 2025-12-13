from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_openai import OpenAI

from langchain_core.output_parsers import StructuredOutputParser, ResponseSchema

load_dotenv()
schemas = [
    ResponseSchema(name="topic", description="The main topic"),
    ResponseSchema(name="summary", description="A 1-line explanation")
]

parser = StructuredOutputParser.from_response_schemas(schemas)

prompt = PromptTemplate(
    input_variables=["topic"],
    template=f"Explain { '{topic}' } and return output as JSON with keys: {parser.get_format_instructions()}"
)

llm = OpenAI(temperature=0)
raw_output = llm.invoke(prompt.format(topic="LangChain"))

# 3️⃣ Parse structured output
structured = parser.parse(raw_output)
print(structured)

