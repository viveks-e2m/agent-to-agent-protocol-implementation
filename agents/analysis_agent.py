from agents.base_agent import BaseAgent
from messages.models import Message, MessageType
from typing import Optional, Dict, Any
import asyncio
import json


class AnalysisAgent(BaseAgent):
    def __init__(self, name: str = "analysis_agent"):
        super().__init__(name)
        
    async def process_message(self, message: Message) -> Optional[Message]:
        """
        Process analysis requests and return insights using LLM.
        """
        try:
            if message.type == MessageType.REQUEST:
                analysis_type = message.content.get("type", "")
                data = message.content.get("data", {})
                
                # Use LLM to perform analysis
                system_prompt = f"You are an expert data analyst specializing in {analysis_type} analysis."
                
                if analysis_type == "sentiment":
                    text = data.get('text', '')
                    user_prompt = f"Analyze the sentiment of the following text: '{text}'\n\nProvide sentiment (positive/negative/neutral), confidence score, and brief explanation."
                elif analysis_type == "trend":
                    values = data.get('values', [])
                    values_str = ", ".join(map(str, values))
                    user_prompt = f"Analyze the trend in the following data: [{values_str}]\n\nProvide trend direction, confidence score, and brief explanation."
                elif analysis_type == "summary":
                    text = data.get('text', '')
                    user_prompt = f"Summarize the following text: '{text}'\n\nProvide a concise summary and key points."
                else:
                    # Format data for other analysis types
                    data_str = "\n".join([f"{k}: {v}" for k, v in data.items()])
                    user_prompt = f"Perform {analysis_type} analysis on the following data:\n\n{data_str}\n\nProvide detailed insights."
                
                analysis_result = await self.generate_response_with_llm(system_prompt, user_prompt)
                
                response_content = {
                    "analysis_type": analysis_type,
                    "result": analysis_result,
                    "confidence": 0.9 if self.llm else 0.7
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
                self.logger.info(f"AnalysisAgent received non-request message: {message.type}")
                # Even for non-request messages, we might want to return a response
                response_content = {
                    "message": f"AnalysisAgent received {message.type.value} message",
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
            return await self.handle_error(e, "processing analysis request")