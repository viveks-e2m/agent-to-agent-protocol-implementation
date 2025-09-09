from typing import Annotated, Dict, Any, List
from langgraph.graph import StateGraph, END
from langgraph.graph.message import add_messages
from typing_extensions import TypedDict
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage


class MultiAgentState(TypedDict):
    messages: Annotated[list, add_messages]
    active_agents: List[str]
    workflow_phase: str
    completed: bool

class MultiAgentWorkflow:
    def __init__(self):
        self.graph = StateGraph(MultiAgentState)
        self._setup_graph()
        
    def _setup_graph(self):
        # Add nodes for different workflow phases
        self.graph.add_node("initialize", self.initialize_node)
        self.graph.add_node("coordinate", self.coordination_node)
        self.graph.add_node("execute", self.execution_node)
        self.graph.add_node("consolidate", self.consolidation_node)
        self.graph.add_node("finalize", self.finalization_node)
        
        # Add edges
        self.graph.add_edge("initialize", "coordinate")
        self.graph.add_edge("coordinate", "execute")
        self.graph.add_edge("execute", "consolidate")
        self.graph.add_edge("consolidate", "finalize")
        self.graph.add_edge("finalize", END)
        
        # Set entry point
        self.graph.set_entry_point("initialize")
        
    def initialize_node(self, state: MultiAgentState) -> Dict[str, Any]:
        # Initialize with empty lists
        return {
            "messages": [],
            "active_agents": ["research_agent", "analysis_agent"],
            "workflow_phase": "initialization",
            "completed": False
        }
        
    def coordination_node(self, state: MultiAgentState) -> Dict[str, Any]:
        # Coordinate between agents
        # Research agent sends request to analysis agent
        research_request = HumanMessage(
            content="Research request for langgraph",
            additional_kwargs={"sender": "research_agent", "recipient": "analysis_agent"}
        )
        
        return {
            "messages": [research_request],
            "active_agents": ["research_agent", "analysis_agent", "decision_agent"],
            "workflow_phase": "coordination"
        }
        
    def execution_node(self, state: MultiAgentState) -> Dict[str, Any]:
        # Agents execute their tasks
        # Analysis agent processes request and responds
        analysis_response = AIMessage(
            content="LangGraph is excellent for multi-agent systems",
            additional_kwargs={"sender": "analysis_agent", "recipient": "research_agent"}
        )
        
        # Decision agent makes a decision
        decision = AIMessage(
            content="Decision: proceed with confidence 0.9",
            additional_kwargs={"sender": "decision_agent", "decision": "proceed", "confidence": 0.9}
        )
        
        return {
            "messages": [analysis_response, decision],
            "active_agents": ["research_agent", "analysis_agent", "decision_agent", "communication_agent"],
            "workflow_phase": "execution"
        }
        
    def consolidation_node(self, state: MultiAgentState) -> Dict[str, Any]:
        # Consolidate results from all agents
        consolidation_message = AIMessage(
            content=f"Consolidated data: {len(state.get("messages", []))} messages processed",
            additional_kwargs={"sender": "workflow_manager", "type": "consolidation"}
        )
        
        return {
            "messages": state.get("messages", []) + [consolidation_message],
            "active_agents": ["research_agent", "analysis_agent", "decision_agent", "communication_agent"],
            "workflow_phase": "consolidation"
        }
        
    def finalization_node(self, state: MultiAgentState) -> Dict[str, Any]:
        # Finalize workflow and mark completion
        final_message = AIMessage(
            content="Multi-agent workflow executed successfully",
            additional_kwargs={"sender": "workflow_manager", "status": "completed"}
        )
        
        return {
            "messages": state.get("messages", []) + [final_message],
            "active_agents": [],
            "workflow_phase": "finalization",
            "completed": True
        }
        
    def compile(self):
        return self.graph.compile()