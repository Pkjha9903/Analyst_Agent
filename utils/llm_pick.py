from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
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
                  llm=ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

          elif Level.lower()=="medium":
                  llm=ChatGoogleGenerativeAI(model="gemini-3.8-flash")

          # elif Level.lower()=="high":
          #                   llm=ChatOpenAI(model_name="gpt-5.6-sol",temperature=0,model_kwargs={
          #               "reasoning_effort": "none"
          #               })

          else:
                  raise ValueError(f"Unsupported level:{Level}")

          return llm