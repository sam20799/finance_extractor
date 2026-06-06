from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from dotenv import load_dotenv

load_dotenv()
print(load_dotenv())

llm = ChatGroq(model="llama-3.3-70b-versatile")

def extractor(text):
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful assistant."),
        ("human", '''from given article extract revenue and eps in JSON format containing 
        the following keys     "revenue_actual","revenue_expected","eps_actual","eps_expected".
        each value must have its unit like million or billion with symbols.
        only return valid JSON no preamble.
        {article}''')
    ])

    # Create the chain using the pipe operator
    chain = prompt | llm

    # Invoke the chain with the required variable
    response = chain.invoke({"article": text})
    parser = JsonOutputParser()
    json_resp = parser.parse(response.content)
    print(json_resp)
    return json_resp



