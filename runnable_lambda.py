# use for making the own custom function as runnables
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from typing import TypedDict
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence,RunnableParallel,RunnablePassthrough,RunnableLambda

load_dotenv()

model1 = ChatGroq(
    model='qwen/qwen3-32b'
)

prompt = PromptTemplate(
    template='make the joke on {topic}',
    input_variables=['topic']
)
parser = StrOutputParser()

def word_counter(text):
    return len(text.split())

chain = RunnableSequence(prompt,model1,parser,RunnableParallel({'joke':RunnablePassthrough(),'word':RunnableLambda(word_counter)}))

result = chain.invoke({'topic':'ai'})
print(result)

print(result['word'])



