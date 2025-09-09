from agents.base_agent import BaseAgent
from messages.models import Message
from typing import Optional
import asyncio
import json

class ResearchAgent(BaseAgent):
    def __init__(self, name: str = "research_agent"):
        super().__init__(name)
        self.knowledge_base = {
            "python": "Python is a high-level programming language known for its simplicity and readability.",
            "langgraph": "LangGraph is a library for building stateful, multi-actor applications with LLMs.",
            "ai": "Artificial Intelligence is the simulation of human intelligence in machines.",
            "llm": "Large Language Models are AI models trained on vast amounts of text data."
        }
        
    async def process_message(self, message: Message) -> Optional[Message]:
        """
        Process research requests and return relevant information.
        """
        try:
            if message.type == "request":
                topic = message.content.get("topic", "").lower()
                if topic in self.knowledge_base:
                    response_content = {
                        "topic": topic,
                        "information": self.knowledge_base[topic],
                        "source": "internal_knowledge_base"
                    }
                else:
                    # Simulate external research
                    await asyncio.sleep(1)  # Simulate research time
                    response_content = {
                        "topic": topic,
                        "information": f"Research findings about {topic}...",
                        "source": "external_research"
                    }
                    
                response = Message(
                    type="response",
                    sender=self.name,
                    recipient=message.sender,
                    content=response_content
                )
                self.state.add_message(response)
                return response
            else:
                self.logger.info(f"ResearchAgent received non-request message: {message.type}")
                return None
        except Exception as e:
            return await self.handle_error(e, "processing research request")