from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional
from messages.models import Message, AgentState, MessageType
import asyncio
import logging
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_core.prompts import ChatPromptTemplate


class BaseAgent(ABC):
    def __init__(self, name: str):
        self.name = name
        self.state = AgentState()
        self.logger = logging.getLogger(f"agent.{name}")
        self.logger.setLevel(logging.INFO)
        
        # Initialize LLM
        try:
            self.llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0.7)
        except Exception as e:
            self.logger.warning(f"Could not initialize LLM: {e}. Using mock responses.")
            self.llm = None
        
    @abstractmethod
    async def process_message(self, message: Message) -> Optional[Message]:
        """
        Process an incoming message and optionally return a response.
        This method should be implemented by all agent subclasses.
        """
        pass
        
    async def send_message(self, recipient: str, content: Any, msg_type: MessageType = MessageType.REQUEST) -> Message:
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
        
    async def broadcast_message(self, content: Any, msg_type: MessageType = MessageType.BROADCAST) -> Message:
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
        
    async def generate_response_with_llm(self, system_prompt: str, user_prompt: str) -> str:
        """
        Generate a response using the LLM.
        """
        if self.llm is None:
            # Mock response if LLM is not available
            return f"Mock response to: {user_prompt}"
            
        try:
            prompt = ChatPromptTemplate.from_messages([
                ("system", system_prompt),
                ("human", user_prompt)
            ])
            
            chain = prompt | self.llm
            response = await chain.ainvoke({})
            return response.content
        except Exception as e:
            self.logger.error(f"Error generating LLM response: {e}")
            return f"Error generating response: {str(e)}"