# use in => topic -> joke -> explain  here explain is print but we want to print the joke also
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from typing import TypedDict
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence,RunnableParallel,RunnablePassthrough

load_dotenv()

model1 = ChatGroq(
    model='qwen/qwen3-32b'
)

prompt1 = PromptTemplate(
    template='write 2 line joke on {topic}',
    input_variables=['topic']
)
prompt2 = PromptTemplate(
    template='explain the {text}'
    ,input_variables=['text']
)

parser = StrOutputParser()

chain = RunnableSequence(prompt1,model1,parser,RunnableParallel({
    'joke':RunnablePassthrough(),'explain':RunnableSequence(prompt2,model1
                                                            ,parser)
}))

result = chain.invoke({'topic':'human behavior'})

print(result)

print(result['joke'])




