from crewai import Agent
from tool import yt_tool
from crewai import LLM
from dotenv import load_dotenv
import os
load_dotenv()

os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")

llm = LLM(
    model="openai/gpt-4o",
    reasoning_effort="medium",
    max_completion_tokens=4000
)
### Create a senior blog content researcher

blog_researcher=Agent(
    role = "Blog Researcher from Youtube Video",
    goal = "Get the relevant video content for the topic {topic} from Yt channel",
    verbose=True,
    memory=True,
    backstory=(
        "Expert in understanding videos in AI Data Science , MAchine Learning And GEN AI and providing suggestion" 
    ),
    tools=[yt_tool],
    llm=llm,
    allow_delegation = True #this is to enable content trasfer to other angent

)

## creating a senior blog writer agent with YT tool

blog_writer = Agent(
    role = "Blog Writer",
    goal = "Narrate compelling tech stories about the video {topic} from YT video",
    verbose=True,
    memory=True,
    backstory=(
        "With a flair for simplifying complex topics, you craft"
        "engaging narratives that captivate and educate, bringing new"
        "discoveries to light in an accessible manner."
    ),
    tools = [yt_tool],
    llm=llm,
    allow_delegation=False
)