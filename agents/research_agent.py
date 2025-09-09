from agents.base_agent import BaseAgent
from messages.models import Message, MessageType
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
            if message.type == MessageType.REQUEST:
                topic = message.content.get("topic", "").lower()
                
                # Check internal knowledge base first
                if topic in self.knowledge_base:
                    information = self.knowledge_base[topic]
                else:
                    # Use LLM to generate research information
                    system_prompt = "You are a research assistant that provides accurate information on various topics."
                    user_prompt = f"Provide detailed information about {topic}. Be concise but informative."
                    information = await self.generate_response_with_llm(system_prompt, user_prompt)
                
                response_content = {
                    "topic": topic,
                    "information": information,
                    "source": "internal_knowledge_base" if topic in self.knowledge_base else "llm_generated"
                }
                
                response = Message(
                    type=MessageType.RESPONSE,
                    sender=self.name,
                    recipient=message.sender,
                    content=response_content
                )
                self.state.add_message(response)
                return response
            else:
                self.logger.info(f"ResearchAgent received non-request message: {message.type}")
                # Even for non-request messages, we might want to return a response
                response_content = {
                    "message": f"ResearchAgent received {message.type.value} message",
                    "status": "acknowledged"
                }
                
                response = Message(
                    type=MessageType.RESPONSE,
                    sender=self.name,
                    recipient=message.sender,
                    content=response_content
                )
                self.state.add_message(response)
                return response
        except Exception as e:
            return await self.handle_error(e, "processing research request")