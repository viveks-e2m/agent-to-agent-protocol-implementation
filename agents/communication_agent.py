from agents.base_agent import BaseAgent
from messages.models import Message
from typing import Optional, Dict, List
import asyncio


class CommunicationAgent(BaseAgent):
    def __init__(self, name: str = "communication_agent"):
        super().__init__(name)
        self.agent_registry: Dict[str, BaseAgent] = {}
        
    async def process_message(self, message: Message) -> Optional[Message]:
        """
        Route messages to appropriate agents using LLM intelligence.
        """
        try:
            # Handle registration requests
            if message.type == "register":
                agent_name = message.content.get("agent_name")
                # In a real implementation, we would register the agent here
                response_content = {
                    "status": "registered",
                    "agent_name": agent_name
                }
                
                response = Message(
                    type="response",
                    sender=self.name,
                    recipient=message.sender,
                    content=response_content
                )
                self.state.add_message(response)
                return response
                
            # Use LLM to analyze message and determine appropriate action
            system_prompt = "You are an intelligent communication coordinator that routes messages between agents."
            user_prompt = f"Analyze this message and determine the best action:\n\nFrom: {message.sender}\nTo: {message.recipient}\nType: {message.type}\nContent: {message.content}\n\nShould this message be routed, broadcast, or require special handling?"
            
            analysis = await self.generate_response_with_llm(system_prompt, user_prompt)
            
            # Handle message routing
            if message.recipient:
                if message.recipient in self.agent_registry:
                    target_agent = self.agent_registry[message.recipient]
                    # In a real implementation, we would forward the message
                    self.logger.info(f"Routing message to {message.recipient}. LLM analysis: {analysis}")
                    return None
                else:
                    error_msg = f"Recipient {message.recipient} not found"
                    self.logger.warning(error_msg)
                    return await self.handle_error(Exception(error_msg), "routing message")
                    
            else:
                self.logger.info(f"CommunicationAgent received unroutable message: {message.type}. LLM analysis: {analysis}")
                return None
        except Exception as e:
            return await self.handle_error(e, "processing communication request")
            
    def register_agent(self, agent: BaseAgent):
        """
        Register an agent with the communication system.
        """
        self.agent_registry[agent.name] = agent
        self.logger.info(f"Registered agent: {agent.name}")
        
    def get_registered_agents(self) -> List[str]:
        """
        Get list of registered agents.
        """
        return list(self.agent_registry.keys())