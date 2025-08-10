from agents import Agent, Runner, RunConfig, OpenAIChatCompletionsModel
from openai import AsyncOpenAI
import os 
from dotenv import load_dotenv

load_dotenv()
GEMINI_API_KEY= os.getenv("GEMINI_API_KEY")
if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY enviorment variable is not set.")

external_client = AsyncOpenAI(
    api_key=GEMINI_API_KEY,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

model = OpenAIChatCompletionsModel(
    model="gemini-2.5-flash",
    openai_client=external_client
)

config = RunConfig(
    model=model,
    model_provider=external_client,
    tracing_disabled=True
    )

agent = Agent(name="Crypto Agent", model=model, instructions="you are a crypto agent your job is to provide information about crypto realtime rates")

res = Runner.run_sync(run_config=config, starting_agent=agent, input="What is the current price of Bitcoin?")
print(res.final_output)
