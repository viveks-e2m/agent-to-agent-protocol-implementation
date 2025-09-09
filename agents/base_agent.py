from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional
from messages.models import Message, AgentState
import asyncio
import logging

class BaseAgent(ABC):
    def __init__(self, name: str):
        self.name = name
        self.state = AgentState()
        self.logger = logging.getLogger(f"agent.{name}")
        self.logger.setLevel(logging.INFO)
        
    @abstractmethod
    async def process_message(self, message: Message) -> Optional[Message]:
        """
        Process an incoming message and optionally return a response.
        This method should be implemented by all agent subclasses.
        """
        pass
        
    async def send_message(self, recipient: str, content: Any, msg_type: str = "request") -> Message:
        """
        Send a message to another agent.
        """
        message = Message(
            type=msg_type,
            sender=self.name,
            recipient=recipient,
            content=content
        )
        self.state.add_message(message)
        self.logger.info(f"Sent message to {recipient}: {content}")
        return message
        
    async def broadcast_message(self, content: Any, msg_type: str = "broadcast") -> Message:
        """
        Broadcast a message to all agents.
        """
        message = Message(
            type=msg_type,
            sender=self.name,
            content=content
        )
        self.state.add_message(message)
        self.logger.info(f"Broadcast message: {content}")
        return message
        
    def get_state(self) -> AgentState:
        """
        Get the current state of the agent.
        """
        return self.state
        
    async def handle_error(self, error: Exception, context: str = "") -> Message:
        """
        Handle an error and return an error message.
        """
        error_content = {
            "error": str(error),
            "context": context
        }
        error_message = Message(
            type="error",
            sender=self.name,
            content=error_content
        )
        self.state.add_message(error_message)
        self.logger.error(f"Error in {context}: {str(error)}")
        return error_message