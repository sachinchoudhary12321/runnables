from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from typing import TypedDict
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence


load_dotenv()

model = ChatGroq(
    model='qwen/qwen3-32b'
)

prompt = PromptTemplate(
    template='write  a  5 line joke on {topic}',
    input_variables=['topic']
)
parser = StrOutputParser()

prompt1 = PromptTemplate(
    template='explain the koke {topic}',
    input_variables=['text']
)

chain = RunnableSequence(prompt,model,parser,prompt1,model,parser)



print(chain.invoke({'topic':'human behavior'}))
