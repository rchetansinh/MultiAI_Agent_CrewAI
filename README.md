# MultiAI Agent CrewAI — YouTube → Blog Post Crew

A learning project that uses **CrewAI** to run a small team of AI agents. One agent researches a topic from a YouTube channel's video transcripts. A second agent turns that research into a blog post and saves it as Markdown.

---

## Table of Contents

1. [What is CrewAI?](#1-what-is-crewai)
2. [Why CrewAI?](#2-why-crewai)
3. [Core concepts](#3-core-concepts)
4. [Where can you use CrewAI?](#4-where-can-you-use-crewai)
5. [This project at a glance](#5-this-project-at-a-glance)
6. [Project structure](#6-project-structure)
7. [Setup and run](#7-setup-and-run)
8. [Code walkthrough](#8-code-walkthrough)
9. [Execution flow](#9-execution-flow)
10. [Known issues and fixes](#10-known-issues-and-fixes)
11. [Ideas for extending](#11-ideas-for-extending)
12. [Quick-recall cheat sheet](#12-quick-recall-cheat-sheet)

---

## 1. What is CrewAI?

**CrewAI** is an open-source Python framework for orchestrating **multi-agent AI systems**. Instead of one big prompt to one LLM, you define several **agents**. Each has a role, a goal and a backstory, and optionally tools. You give them **tasks**, and a **crew** coordinates them to reach a result.

Think of it as staffing a small company:

| Real world | CrewAI |
|---|---|
| Employee with a job title | `Agent` (role, goal, backstory) |
| Work ticket | `Task` (description, expected output) |
| Software or access they use | `Tool` |
| The team and its workflow | `Crew` + `Process` |
| Manager's brief | `crew.kickoff(inputs={...})` |

## 2. Why CrewAI?

**Why multi-agent instead of one prompt?**
- **Specialisation:** a focused role ("Researcher", "Writer") gives better, more consistent output than one do-everything prompt.
- **Decomposition:** complex work is split into small, checkable steps.
- **Tool use:** each agent gets only the tools it needs.
- **Hand-off:** one task's output becomes context for the next.

**Why CrewAI over other frameworks (LangChain, AutoGen, LangGraph)?**
- **Simple, readable mental model:** roles, tasks and crews map to how people think about teams.
- **Quick to start:** a working crew takes about 50 lines.
- **Built-in features:** memory, caching, delegation, rate limiting, sequential or hierarchical processes, and file outputs.
- **Model-agnostic:** works with OpenAI, Anthropic, Hugging Face, Ollama and others through its `LLM` class.
- **Tool ecosystem:** `crewai_tools` ships ready-made tools (web search, file reading, scraping, YouTube and more) and lets you write your own with `@tool`.

**Trade-offs to remember:**
- Less fine-grained control than graph-based frameworks such as LangGraph.
- Autonomous agents can be slow, costly and non-deterministic. Every agent step is an LLM call.
- Output quality depends heavily on prompts (role, goal, backstory, task description).
- The API changes quickly between versions, so pin the version.

## 3. Core concepts

### Agent
An autonomous worker backed by an LLM. Key parameters:
- `role`: job title, which shapes behaviour.
- `goal`: what it is trying to achieve. It can contain `{placeholders}` filled from `kickoff(inputs=...)`.
- `backstory`: persona and context that steer style and expertise.
- `tools`: list of tools it may call.
- `llm`: which model to use.
- `memory`: remember context across steps and runs.
- `allow_delegation`: can it hand work to other agents?
- `verbose`: print its reasoning and steps.

### Task
A unit of work assigned to one agent:
- `description`: what to do.
- `expected_output`: the format and content of the result. The LLM is steered to match it.
- `agent`: who does it.
- `tools`: task-level tools that override the agent's.
- `output_file`: save the result to a file.
- `async_execution`: run without blocking.
- `context`: other tasks whose outputs feed in. In a sequential crew, earlier outputs are passed along automatically.

### Tool
A function an agent can call, for example search, scrape or read a file. Create one with the `@tool("name")` decorator. The **docstring and type hints matter**, because the LLM reads them to decide when and how to call the tool.

### Crew
The team: a list of agents, a list of tasks, and settings:
- `process`: `Process.sequential` (tasks run in order) or `Process.hierarchical` (a manager agent delegates).
- `memory`, `cache`, `max_rpm` (rate limit), `share_crew`.

### Process
- **Sequential:** Task 1 → Task 2 → ... Output flows forward.
- **Hierarchical:** a manager LLM plans, delegates and validates.

### Kickoff
`crew.kickoff(inputs={...})` starts execution. Inputs replace `{topic}`-style placeholders in agent and task text.

## 4. Where can you use CrewAI?

| Domain | Example crew |
|---|---|
| **Content and marketing** | Researcher → Writer → Editor → SEO optimiser; social media post generation |
| **Research and analysis** | Market research, competitor analysis, literature reviews |
| **Software engineering** | Planner → Coder → Reviewer → Tester agents; automated code review and docs |
| **Customer support** | Triage agent → Knowledge-base agent → Response drafter |
| **Sales and recruiting** | Lead enrichment, outreach drafts, resume screening |
| **Finance** | News gatherer → Analyst → Report writer |
| **Data and ops** | Data cleaning, report generation, log or incident summarisation |
| **Education** | Course outline planner → Lesson writer → Quiz generator |

**Good fit:** multi-step workflows that need research, reasoning and writing, where each step is naturally a "role".
**Poor fit:** simple single-LLM-call tasks, strictly deterministic pipelines, or latency-critical paths.

## 5. This project at a glance

**Goal:** given a `topic`, produce a blog post based on the YouTube channel `@krishnaik06`.

**Crew:**

| Agent | Role | Tools | Delegation |
|---|---|---|---|
| `blog_researcher` | Finds relevant video content for the topic | `yt_tool` | Yes |
| `blog_writer` | Writes an engaging blog post from the research | `yt_tool` | No |

**Tasks:**
1. `research_task` (researcher): identify the video and write a 3-paragraph report.
2. `write_task` (writer): summarise and write the blog, saved to `new-blog-post.md`.

**Process:** sequential. **Default topic:** `"AI VS ML VS DL vs Data Science"`.

**Tech stack:**
- Python 3.13, managed with **uv**
- `crewai`, `crewai-tools`
- `scrapetube` (list channel videos without the YouTube API)
- `youtube-transcript-api` (fetch transcripts)
- `python-dotenv` (load the API key from `.env`)
- OpenAI `gpt-4o` as the LLM

## 6. Project structure

```
MultiAI_Agent_CrewAI/
├── pyproject.toml          # uv project config and dependencies
├── requirements.txt        # pip-style dependency list (partial)
├── uv.lock                 # locked versions
├── .python-version         # 3.13
├── .gitignore              # ignores .venv and .env
├── .env                    # (you create) OPENAI_API_KEY=...
└── src/multiai_agent_crewai/
    ├── __init__.py         # placeholder main()
    ├── tool.py             # custom YouTube search tool
    ├── agents.py           # LLM config + 2 agents
    ├── tasks.py            # 2 tasks
    ├── crew.py             # assembles the crew and kicks it off (entry point)
    ├── new-blog-post.md    # generated output
    └── .crewai/            # CrewAI runtime state
```

Dependency chain: `tool.py` ← `agents.py` ← `tasks.py` ← `crew.py`.

## 7. Setup and run

```bash
# 1. Install dependencies (uv)
uv sync            # note: crewai is currently in the *dev* group, see section 10

# 2. Add your API key
echo "OPENAI_API_KEY=sk-..." > .env

# 3. Run from inside the package folder
#    (the files use plain imports like `from tool import yt_tool`)
cd src/multiai_agent_crewai
uv run python crew.py
```

Output is printed to the terminal and written to `new-blog-post.md`.

To change the topic, edit the `inputs={'topic': '...'}` line in `crew.py`.

## 8. Code walkthrough

### `tool.py`: the custom tool
- Decorated with `@tool("YouTube Channel Search")`, so CrewAI exposes it to agents.
- Steps:
  1. `scrapetube.get_channel(channel_username="krishnaik06", limit=5)` gets the latest 5 videos.
  2. For each video, `YouTubeTranscriptApi().fetch(video_id)` downloads the transcript.
  3. If the query appears in the title or transcript, it appends the title, link and first 1500 characters.
  4. Returns the matches joined together, or `"No matching videos found."`.
- The commented-out `YoutubeChannelSearchTool` is the ready-made alternative from `crewai_tools`. It needs embeddings, and the custom tool avoids that.

### `agents.py`: the team members
- `load_dotenv()` loads `.env`, and the key is set into `os.environ["OPENAI_API_KEY"]`.
- `LLM(model="openai/gpt-4o", reasoning_effort="medium", max_completion_tokens=4000)` is the model config. The `provider/model` format is LiteLLM style.
- **Researcher:** `allow_delegation=True`, `memory=True`, tool `yt_tool`.
- **Writer:** `allow_delegation=False`, `memory=True`, tool `yt_tool`.
- `{topic}` in `goal` is filled at kickoff.

### `tasks.py`: the work
- `research_task` expects a "comprehensive 3 paragraphs long report".
- `write_task` has `output_file='new-blog-post.md'` and `async_execution=False`, so it runs after research and receives its output as context.

### `crew.py`: orchestration
- `Crew(agents=[...], tasks=[...], process=Process.sequential, memory=True, cache=True, max_rpm=100, share_crew=True)`
- `crew.kickoff(inputs={'topic': ...})` runs everything and returns the final result.
- `cache=True` caches tool results. `max_rpm=100` throttles API calls. `share_crew=True` shares anonymised crew info with CrewAI for improvement, so **set it to `False` if you want no sharing**.

## 9. Execution flow

```
kickoff(topic)
   │
   ▼
[research_task] → blog_researcher → calls yt_tool(query)
   │                                  └─ scrapetube → transcripts → matches
   ▼  (3-paragraph report passed as context)
[write_task] → blog_writer → (optionally yt_tool) → drafts blog
   │
   ▼
new-blog-post.md  +  printed result
```

## 10. Known issues and fixes

Review these first when you come back. Some were spotted while writing this README and are not yet fixed.

| # | File | Issue | Fix |
|---|---|---|---|
| 1 | `tool.py` | `print(video)` runs **before** `video` is defined, which raises `NameError` when the tool is called | Delete the line, or move it inside the loop |
| 2 | `tool.py` | Link is built as `https://youtube.com{video_id}`, which is missing `/watch?v=` | `f"https://youtube.com/watch?v={video_id}"` |
| 3 | `agents.py` | `verboe=True` is a typo, so verbose output is not enabled | Use `verbose=True` |
| 4 | `agents.py` | The `llm` object is created but **never passed to the agents**, so they use the default model | Add `llm=llm` to both `Agent(...)` calls |
| 5 | `agents.py` | `os.environ["OPENAI_API_KEY"] = os.getenv(...)` crashes with `TypeError` if the key is missing | Drop that line (`load_dotenv()` already sets it) or check for `None` |
| 6 | `agents.py` | Typos in text ("videio", "MAchine"), which slightly degrade prompts | Fix spelling |
| 7 | `pyproject.toml` | `crewai` and the other libraries are under `[dependency-groups].dev`, so `dependencies = []` | Move them to `dependencies` (`uv add crewai ...`) |
| 8 | `pyproject.toml` | Console script `multiai_agent_crewai:main` only prints "Hello" and does not run the crew | Wrap the kickoff in `main()` |
| 9 | `crew.py` | The crew runs at **import time** with no `if __name__ == "__main__":` guard | Add the guard |
| 10 | imports | `from tool import ...` works only when run from the package directory | Use relative imports (`from .tool import ...`) for package use |
| 11 | `requirements.txt` | Missing `scrapetube` and `youtube-transcript-api` | Add them |
| 12 | `tool.py` | The channel is hard-coded, and failures are swallowed by a bare `except Exception: continue` | Parametrise the channel and log errors |
| 13 | output | `new-blog-post.md` states "couldn't verify a matching video", which suggests the tool returned nothing, probably because of issue 1 or too narrow a match | Fix the tool, then search keywords rather than the whole topic string |

Note on #13: `query.lower() in text.lower()` needs an exact substring match, so a long topic like "AI VS ML VS DL vs Data Science" rarely matches a transcript. Matching on individual keywords improves hit rate.

## 11. Ideas for extending

- Add an **Editor** agent (proofreading and SEO) as a third task.
- Switch to `Process.hierarchical` with a manager LLM.
- Use a free or local LLM (Hugging Face via `langchain-huggingface`, or Ollama) to cut cost.
- Make the channel and topic CLI arguments.
- Use `YoutubeChannelSearchTool` or a RAG tool for semantic search over transcripts.
- Add `guardrail` and `output_pydantic` for structured, validated outputs.
- Move agents and tasks to YAML config (`crewai create crew` scaffolding) to separate prompts from code.

## 12. Quick-recall cheat sheet

```python
from crewai import Agent, Task, Crew, Process, LLM
from crewai.tools import tool

@tool("My Tool")
def my_tool(query: str) -> str:
    """Docstring tells the LLM when to use this."""
    ...

agent = Agent(role="...", goal="... {topic}", backstory="...",
              tools=[my_tool], llm=LLM(model="openai/gpt-4o"), verbose=True)

task = Task(description="...", expected_output="...", agent=agent,
            output_file="out.md")

crew = Crew(agents=[agent], tasks=[task], process=Process.sequential)
print(crew.kickoff(inputs={"topic": "something"}))
```

**One-line summary:** Agents (who) + Tasks (what) + Tools (how) + Crew/Process (workflow) → `kickoff()`.

**Official docs:** https://docs.crewai.com
