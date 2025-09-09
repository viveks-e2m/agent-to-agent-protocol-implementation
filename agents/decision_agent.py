from agents.base_agent import BaseAgent
from messages.models import Message, MessageType
from typing import Optional, Dict, Any
import asyncio
import random


class DecisionAgent(BaseAgent):
    def __init__(self, name: str = "decision_agent"):
        super().__init__(name)
        
    async def process_message(self, message: Message) -> Optional[Message]:
        """
        Process decision requests and return decisions using LLM.
        """
        try:
            if message.type == MessageType.REQUEST:
                decision_type = message.content.get("type", "")
                data = message.content.get("data", {})
                
                # Use LLM to make decision
                system_prompt = f"You are an expert decision maker specializing in {decision_type} decisions."
                # Format the data properly for the prompt
                data_str = "\n".join([f"{k}: {v}" for k, v in data.items()])
                user_prompt = f"Based on the following data, make a {decision_type} decision:\n\n{data_str}\n\nProvide your decision and reasoning."
                
                decision_result = await self.generate_response_with_llm(system_prompt, user_prompt)
                
                response_content = {
                    "decision_type": decision_type,
                    "decision": decision_result,
                    "confidence": 0.9 if self.llm else 0.7,
                    "reasoning": "Decision made using LLM analysis"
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
                self.logger.info(f"DecisionAgent received non-request message: {message.type}")
                # Even for non-request messages, we might want to return a response
                response_content = {
                    "message": f"DecisionAgent received {message.type.value} message",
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
            return await self.handle_error(e, "processing decision request")