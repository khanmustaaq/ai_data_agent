#Switch for choosing the LLM model to use."
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file


def pick_llm(level: str):

    if level.lower() == "low":
        llm = ChatOpenAI(model_name="gpt-5.6-luna", temperature=0 , model_kwargs={"reasoning_effort":"none"}, max_tokens=1000) 
    elif level.lower() == "medium":
        llm = ChatOpenAI(model_name="gpt-5.6-terra", temperature=0 , model_kwargs={"reasoning_effort":"none"},max_tokens=2000)
    elif level.lower() == "high":
        llm = ChatOpenAI(model_name="gpt-5.6-sol", temperature=0 , model_kwargs={"reasoning_effort":"none"}, max_tokens=3000)
    else:
        raise ValueError("Invalid level. Please choose from 'low', 'medium', or 'high'.")

    return llm 

llm_obj = pick_llm("low") # Example usage, you can change the level as needed

if __name__ == "__main__":
    # Example usage
    print(llm_obj.invoke("What is the capital of France?"))