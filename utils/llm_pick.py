from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()
def pick_llm(Level:str):
          """
          Picks the appropriate LLM based on the level of question.

          Args:
            level (str): The level of the question, can be easy, medum or hard.

          Returns:
            str:The name of llm to be used 
          """

          if Level.lower()=="low":
                  llm=ChatOpenAI(model_name="gpt-6-luna",temperature=0,model_kwargs={
                        "reasoning_effort": "none"})

          elif Level.lower=="medium":
                  llm=ChatOpenAI(model_name="gpt-5.6-terra",temperature=0,model_kwargs={
                        "reasoning_effort": "none"})

          elif Level.lower=="high":
                            llm=ChatOpenAI(model_name="gpt-5.6-sol",temperature=0,model_kwargs={
                        "reasoning_effort": "none"})

          else:
                  raise ValueError(f"Unsupported level:{Level}")

          return llm

llm_obj=pick_llm("low")
result=llm_obj.invoke("What is capital of France?")
print(result.content)