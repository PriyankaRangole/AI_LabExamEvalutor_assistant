from config import *
llm = ChatGroq(

    api_key=GROQ_API_KEY,

    model=MODEL_NAME,

    temperature=TEMPERATURE

)

def invoke(prompt):
    return llm.invoke(prompt)