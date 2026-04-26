from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from typing import TypedDict
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence,RunnableParallel

load_dotenv()

model1 = ChatGroq(
    model='qwen/qwen3-32b'
)

prompt1 = PromptTemplate(
    template='make the notes on {topic}',
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template='make the question on {topic}',
    input_variables=['topic']
)
model2 = ChatGroq(
    model='qwen/qwen3-32b'
)

parser = StrOutputParser()

chain = RunnableParallel({'notes':RunnableSequence(prompt1,model1,parser),'question':RunnableSequence(prompt2,model2,parser)})
print(chain.invoke({'topic':'machin learning'}))
