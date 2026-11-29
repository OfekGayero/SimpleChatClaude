from dotenv import load_dotenv
load_dotenv()

from pydantic import BaseModel, Field
from langchain_anthropic import ChatAnthropic
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import ChatPromptTemplate

class AuthorCard(BaseModel):
    name: str = Field(description="Full name of the author")
    birth_year: int = Field(description="Year the author was born")
    is_alive: bool = Field(description="True if the author is still alive")
    books_count: int = Field(description="Number of books the author published")

    def __str__(self):
        return f"Name: {self.name}\nBirth Year: {self.birth_year}\nIs Alive: {self.is_alive}\nBooks Count: {self.books_count}"

parser = PydanticOutputParser(pydantic_object=AuthorCard)

prompt = ChatPromptTemplate.from_template(
    "Give me information about the author {author}.\n{format_instructions}"
).partial(format_instructions=parser.get_format_instructions())

llm = ChatAnthropic(model="claude-haiku-4-5-20251001")

chain = prompt | llm | parser

author = chain.invoke({"author": "George R.R Martin"})

print(author)

author2 = chain.invoke({"author": "Shay Agnon"})

print(author2)