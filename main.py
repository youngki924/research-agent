
from pathlib import Path

from dotenv import load_dotenv

# Load credentials before importing the agent: its module creates the Gemini
# client during import, and the client reads GOOGLE_API_KEY at that point.
load_dotenv(Path(__file__).resolve().with_name(".env"))

from agents.research_agent import research_agent  # noqa: E402

question = """
Research Kafka vs RabbitMQ.

Compare:

1. Architecture and design
2. Message ordering
3. Message delivery guarantees
4. Scalability and performance
5. Message persistence
6. AWS integration

Recommend which technology is better
for an event-driven microservices architecture.

Use official documentation where possible.
"""

response = research_agent.invoke({
    "messages": [
        {
            "role": "user",
            "content": question
        }
    ]
})

print("\n========== RESEARCH REPORT ==========\n")

print(response["messages"][-1].content)
