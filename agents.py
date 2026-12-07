import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from tools import web_search, scrape_url


# Load environment variables
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")


llm = ChatGoogleGenerativeAI(
    model="gemini-3.8-flash",
    google_api_key=api_key,
    timeout=120,
    max_retries=2
)


# AGENT 1: Search Agent
def build_search_agent():

    return create_agent(
        model=llm,
        tools=[web_search],
        system_prompt=(
            "You are an expert research search agent. "
            "Use the web_search tool to find recent, reliable "
            "and relevant information about the given topic. "
            "Collect useful URLs, titles and research findings. "
            "Search at most 2 times, using different queries. Your final answer must list "
            "the full URL of every source you used."
        )
    )


# AGENT 2: Reader Agent
def build_reader_agent():

    return create_agent(
        model=llm,
        tools=[scrape_url],
        system_prompt=(
            "You are an expert research reader. "
            "Use the scrape_url tool to extract useful information "
            "from the provided URLs. Focus on relevant facts, "
            "key findings and important details."
        )
    )


# EXTRACTION CHAIN
# Reads pages that the pipeline has already scraped (one LLM call, no tool loop)
extractor_prompt = ChatPromptTemplate.from_messages([

    (
        "system",
        "You are an expert research extractor. "
        "You only use information that appears in the pages you are given."
    ),

    (
        "human",
        """Extract the information that is relevant to the topic below.

Topic: {topic}

Pages:
{pages}

Instructions:
- List important facts, statistics, dates, definitions and insights.
- Put the source URL next to every finding.
- Ignore navigation text, advertising and anything off topic.
- Do not add facts that are not in the pages. If a page has nothing relevant, say so.
- Do not repeat the same point from different pages; note when sources agree."""
    ),

])

extractor_chain = (
    extractor_prompt
    | llm
    | StrOutputParser()
)


# WRITER CHAIN
writer_prompt = ChatPromptTemplate.from_messages([

    (
        "system",
        "You are an expert research writer. "
        "Write clear, structured and professional research reports. "
        "You never invent facts, statistics, quotes or references."
    ),

    (
        "human",
        """Write a detailed research report on the topic below.

Topic: {topic}

Research Gathered:
{research}

Structure the report with these Markdown sections, in this order:

# Research Title
## Executive Summary
## Introduction and Background
## Research Objectives
## Detailed Research Findings
## Data Analysis and Key Insights
## Trends and Observations
## Challenges and Potential Risks
## Conclusion
## References and Source URLs

Rules:
- Use headings, subheadings and bullet points. Use a Markdown table where it makes comparisons clearer.
- Use only facts found in the research above. Never invent statistics, quotes or sources.
- If something cannot be verified from the research, say so clearly instead of guessing.
- Under References and Source URLs, list only URLs that appear in the research above, one per line.
- Be detailed, factual and professional."""
    ),

])

writer_chain = (
    writer_prompt
    | llm
    | StrOutputParser()
)


# CRITIC CHAIN
critic_prompt = ChatPromptTemplate.from_messages([

    (
        "system",
        "You are a sharp and constructive research critic. "
        "You can only judge the text of the report. You cannot browse the web or verify facts. "
        "Be honest, analytical and specific."
    ),

    (
        "human",
        """Review the research report below and evaluate it strictly.

Report:
{report}

Respond in exactly this format:

Overall Score: X/10

| Criterion | Score | Comment |
|---|---|---|
| Accuracy | X/10 | ... |
| Relevance | X/10 | ... |
| Completeness | X/10 | ... |
| Clarity | X/10 | ... |
| Source credibility | X/10 | ... |

Strengths:
- ...

Areas to Improve:
- ...

Unsupported or unverifiable claims:
- ... (write "None found" if there are none)

Missing information or repetition:
- ...

Suggested improvements:
- ...

One line verdict:
..."""
    ),

])

critic_chain = (
    critic_prompt
    | llm
    | StrOutputParser()
)