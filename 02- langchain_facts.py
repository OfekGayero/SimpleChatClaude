from dotenv import load_dotenv
load_dotenv()

from langchain_anthropic import ChatAnthropic
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

llm = ChatAnthropic(model="claude-haiku-4-5-20251001")

prompt = ChatPromptTemplate.from_template(
    "Tell me 3 facts about {topic}"
)

parser = StrOutputParser()

chain = prompt | llm | parser

result = chain.invoke({"topic": "Afeka College"})
print(result)

