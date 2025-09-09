from typing import Dict, List, Optional
from agents.base_agent import BaseAgent
from agents.research_agent import ResearchAgent
from agents.analysis_agent import AnalysisAgent
from agents.decision_agent import DecisionAgent
from agents.communication_agent import CommunicationAgent
from messages.models import MessageType
import asyncio

class AgentManager:
    def __init__(self):
        self.agents: Dict[str, BaseAgent] = {}
        self.message_queue: List[dict] = []
        
    def register_agent(self, agent: BaseAgent):
        """Register an agent with the manager."""
        self.agents[agent.name] = agent
        
    def create_default_agents(self):
        """Create and register default agents."""
        agents = [
            ResearchAgent(),
            AnalysisAgent(),
            DecisionAgent(),
            CommunicationAgent()
        ]
        
        for agent in agents:
            self.register_agent(agent)
            
    def get_agent(self, name: str) -> Optional[BaseAgent]:
        """Get an agent by name."""
        return self.agents.get(name)
        
    def get_all_agents(self) -> List[BaseAgent]:
        """Get all registered agents."""
        return list(self.agents.values())
        
    def get_agent_names(self) -> List[str]:
        """Get names of all registered agents."""
        return list(self.agents.keys())
        
    async def send_message(self, sender: str, recipient: str, content: dict, msg_type = "request"):
        """Send a message from one agent to another."""
        if sender not in self.agents:
            raise ValueError(f"Sender agent '{sender}' not found")
            
        if recipient not in self.agents:
            raise ValueError(f"Recipient agent '{recipient}' not found")
            
        # Convert string message type to MessageType enum
        if isinstance(msg_type, str):
            msg_type_enum = getattr(MessageType, msg_type.upper(), MessageType.REQUEST)
        else:
            msg_type_enum = msg_type
            
        message = await self.agents[sender].send_message(recipient, content, msg_type_enum)
        self.message_queue.append({
            "message": message,
            "processed": False
        })
        
        # Process the message
        response = await self.agents[recipient].process_message(message)
        if response:
            self.message_queue.append({
                "message": response,
                "processed": False
            })
            
        return response
        
    async def broadcast_message(self, sender: str, content: dict, msg_type: str = "broadcast"):
        """Broadcast a message from one agent to all others."""
        if sender not in self.agents:
            raise ValueError(f"Sender agent '{sender}' not found")
            
        message = await self.agents[sender].broadcast_message(content, msg_type)
        
        # Send to all other agents
        responses = []
        for agent_name, agent in self.agents.items():
            if agent_name != sender:
                self.message_queue.append({
                    "message": message,
                    "processed": False
                })
                response = await agent.process_message(message)
                if response:
                    responses.append(response)
                    self.message_queue.append({
                        "message": response,
                        "processed": False
                    })
                    
        return responses
        
    def get_message_history(self) -> List[dict]:
        """Get the complete message history."""
        return self.message_queue
        
    async def run_agent_interaction_demo(self):
        """Run a demonstration of agent interactions."""
        print("Starting Agent-to-Agent Communication Demo")
        print("=" * 50)
        
        # Create agents if none exist
        if not self.agents:
            self.create_default_agents()
            
        print(f"Registered agents: {', '.join(self.get_agent_names())}")
        print()
        
        # Demonstrate direct messaging
        print("1. Direct Messaging Demo:")
        research_request = {
            "topic": "langgraph",
            "depth": "detailed"
        }
        
        response = await self.send_message(
            "communication_agent", 
            "research_agent", 
            research_request, 
            "request"
        )
        
        if response:
            print(f"   Research Agent Response: {response.content}")
        print()
        
        # Demonstrate analysis request
        print("2. Analysis Request Demo:")
        analysis_request = {
            "type": "sentiment",
            "data": {
                "text": "LangGraph is an amazing tool for building multi-agent systems with LLMs"
            }
        }
        
        response = await self.send_message(
            "communication_agent",
            "analysis_agent",
            analysis_request,
            "request"
        )
        
        if response:
            print(f"   Analysis Agent Response: {response.content}")
        print()
        
        # Demonstrate decision making
        print("3. Decision Making Demo:")
        decision_request = {
            "type": "approval",
            "data": {
                "confidence": 0.85,
                "risk_score": 0.3
            }
        }
        
        response = await self.send_message(
            "communication_agent",
            "decision_agent",
            decision_request,
            "request"
        )
        
        if response:
            print(f"   Decision Agent Response: {response.content}")
        print()
        
        # Demonstrate broadcasting
        print("4. Broadcasting Demo:")
        broadcast_content = {
            "announcement": "Agent communication demo phase complete",
            "status": "intermediate"
        }
        
        responses = await self.broadcast_message(
            "communication_agent",
            broadcast_content,
            "broadcast"
        )
        
        print(f"   Broadcast sent to {len(responses)} agents")
        print()
        
        print("Agent Interaction Demo Complete!")
        print("=" * 50)
        
        return self.message_queue