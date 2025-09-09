from agents.base_agent import BaseAgent
from messages.models import Message
from typing import Optional, Dict, Any
import asyncio
import random

class DecisionAgent(BaseAgent):
    def __init__(self, name: str = "decision_agent"):
        super().__init__(name)
        self.decision_criteria = {
            "priority": ["critical", "high", "medium", "low"],
            "risk_tolerance": 0.7,
            "confidence_threshold": 0.8
        }
        
    async def process_message(self, message: Message) -> Optional[Message]:
        """
        Process decision requests and return decisions.
        """
        try:
            if message.type == "request":
                decision_type = message.content.get("type", "")
                data = message.content.get("data", {})
                
                decision = await self._make_decision(decision_type, data)
                
                response_content = {
                    "decision_type": decision_type,
                    "decision": decision,
                    "confidence": random.uniform(0.7, 0.95),
                    "reasoning": f"Decision made based on {decision_type} analysis"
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
                self.logger.info(f"DecisionAgent received non-request message: {message.type}")
                return None
        except Exception as e:
            return await self.handle_error(e, "processing decision request")
            
    async def _make_decision(self, decision_type: str, data: Dict[str, Any]) -> str:
        """
        Make a decision based on the type and data provided.
        """
        await asyncio.sleep(0.5)  # Simulate decision making time
        
        if decision_type == "approval":
            confidence = data.get("confidence", 0)
            if confidence >= self.decision_criteria["confidence_threshold"]:
                return "approved"
            else:
                return "rejected"
                
        elif decision_type == "priority":
            priority = data.get("priority", "medium")
            priority_levels = self.decision_criteria["priority"]
            if priority_levels.index(priority) <= priority_levels.index("high"):
                return "proceed"
            else:
                return "defer"
                
        elif decision_type == "risk":
            risk_score = data.get("risk_score", 0)
            if risk_score <= self.decision_criteria["risk_tolerance"]:
                return "accept"
            else:
                return "mitigate"
                
        else:
            # Random decision for other types
            options = ["proceed", "defer", "escalate", "reject"]
            return random.choice(options)