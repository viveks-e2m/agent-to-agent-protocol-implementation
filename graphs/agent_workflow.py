from typing import Annotated, Dict, Any
from langgraph.graph import StateGraph, END
from langgraph.graph.message import add_messages
from typing_extensions import TypedDict
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage


class AgentWorkflowState(TypedDict):
    messages: Annotated[list, add_messages]
    current_agent: str
    task_complete: bool
    context: Dict[str, Any]

class AgentWorkflowState(TypedDict):
    messages: Annotated[list, add_messages]
    current_agent: str
    task_complete: bool
    context: Dict[str, Any]

class AgentWorkflow:
    def __init__(self):
        self.graph = StateGraph(AgentWorkflowState)
        self._setup_graph()
        
    def _setup_graph(self):
        # Add nodes for different agent types
        self.graph.add_node("research", self.research_node)
        self.graph.add_node("analysis", self.analysis_node)
        self.graph.add_node("decision", self.decision_node)
        self.graph.add_node("communicate", self.communication_node)
        
        # Add edges
        self.graph.add_edge("research", "analysis")
        self.graph.add_edge("analysis", "decision")
        self.graph.add_edge("decision", "communicate")
        self.graph.add_edge("communicate", END)
        
        # Set entry point
        self.graph.set_entry_point("research")
        
    def research_node(self, state: AgentWorkflowState) -> Dict[str, Any]:
        # Simulate research agent processing
        new_message = AIMessage(
            content="LangGraph is a powerful library for building stateful, multi-actor applications with LLMs.",
            additional_kwargs={"topic": "langgraph", "sender": "research_agent"}
        )
        
        return {
            "messages": [new_message],
            "current_agent": "research_agent",
            "context": {"research_complete": True}
        }
        
    def analysis_node(self, state: AgentWorkflowState) -> Dict[str, Any]:
        # Simulate analysis agent processing
        new_message = AIMessage(
            content="LangGraph enables complex multi-agent workflows.",
            additional_kwargs={"analysis_type": "summary", "sender": "analysis_agent"}
        )
        
        return {
            "messages": [new_message],
            "current_agent": "analysis_agent",
            "context": {"analysis_complete": True}
        }
        
    def decision_node(self, state: AgentWorkflowState) -> Dict[str, Any]:
        # Simulate decision agent processing
        new_message = AIMessage(
            content="Workflow should continue to communication phase.",
            additional_kwargs={"decision": "proceed", "sender": "decision_agent"}
        )
        
        return {
            "messages": [new_message],
            "current_agent": "decision_agent",
            "task_complete": True,
            "context": {"decision_made": True}
        }
        
    def communication_node(self, state: AgentWorkflowState) -> Dict[str, Any]:
        # Simulate communication agent processing
        new_message = AIMessage(
            content="Agent-to-agent communication demo completed successfully.",
            additional_kwargs={"status": "workflow_complete", "sender": "communication_agent"}
        )
        
        return {
            "messages": [new_message],
            "current_agent": "communication_agent",
            "task_complete": True
        }
        
    def compile(self):
        return self.graph.compile()