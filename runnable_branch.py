from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from typing import TypedDict
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence,RunnableParallel,RunnablePassthrough,RunnableLambda,RunnableBranch

load_dotenv()

model = ChatGroq(
    model='qwen/qwen3-32b'
)
prompt = PromptTemplate(
    template='make the report on {topic}',
    input_variables=['topic']
)
parser = StrOutputParser()

prompt2 = PromptTemplate(
    template='summarize the following text \n {text}',
    input_variables=['text']
)

chain = RunnableSequence(prompt,model,parser,RunnableBranch(
    (lambda x:len(x.split())>500,RunnableSequence(prompt2,model,parser)), 
    RunnablePassthrough()
))

result = chain.invoke({'topic':'ai'})

print(result)

