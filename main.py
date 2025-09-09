#!/usr/bin/env python3

"""
Main entry point for the Agent-to-Agent Communication Demo using LangGraph
"""

import asyncio
import sys
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Add the current directory to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from utils.agent_manager import AgentManager
from graphs.agent_workflow import AgentWorkflow
from graphs.multi_agent_workflow import MultiAgentWorkflow
from langchain_core.messages import AIMessage, HumanMessage
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def run_simple_agent_demo():
    """Run a simple agent-to-agent communication demo."""
    print("\n🧪 Running Simple Agent-to-Agent Communication Demo")
    print("=" * 60)
    
    agent_manager = AgentManager()
    await agent_manager.run_agent_interaction_demo()
    
    # Print message history
    print("\n📝 Message History:")
    for i, msg_entry in enumerate(agent_manager.get_message_history()):
        msg = msg_entry["message"]
        print(f"  {i+1}. [{msg.type.value}] {msg.sender} -> {msg.recipient or 'BROADCAST'}: {msg.content}")
    
    print("\n✅ Simple Agent Demo Complete!\n")

async def run_langgraph_workflow_demo():
    """Run a LangGraph workflow demo."""
    print("\n🔄 Running LangGraph Workflow Demo")
    print("=" * 60)
    
    # Create and compile the workflow
    workflow = AgentWorkflow()
    app = workflow.compile()
    
    # Run the workflow
    inputs = {"messages": [], "current_agent": "", "task_complete": False, "context": {}}
    
    # Stream the workflow execution
    print("Executing workflow steps:")
    result = None
    for output in app.stream(inputs):
        for key, value in output.items():
            agent = value.get("current_agent", "N/A")
            print(f"  → {key}: {agent}")
            result = value
    
    print(f"\nFinal result: {result}")
    print("\n✅ LangGraph Workflow Demo Complete!\n")

async def run_multi_agent_workflow_demo():
    """Run a multi-agent LangGraph workflow demo."""
    print("\n🔗 Running Multi-Agent LangGraph Workflow Demo")
    print("=" * 60)
    
    # Create and compile the multi-agent workflow
    workflow = MultiAgentWorkflow()
    app = workflow.compile()
    
    # Run the workflow
    inputs = {
        "messages": [],
        "active_agents": [],
        "workflow_phase": "start",
        "completed": False
    }
    
    # Stream the workflow execution
    print("Executing multi-agent workflow:")
    result = None
    step_count = 0
    for output in app.stream(inputs):
        for key, value in output.items():
            step_count += 1
            phase = value.get('workflow_phase', 'N/A')
            agents = len(value.get('active_agents', []))
            print(f"  {step_count}. Phase: {phase} | Active agents: {agents}")
            result = value
    
    print(f"\nFinal workflow state: {result.get('workflow_phase', 'Unknown')}"
)

async def main():
    """Main function to run all demos."""
    print("🚀 Agent-to-Agent Communication Demo with LangGraph")
    print("=" * 60)
    print("This demo showcases different approaches to agent-to-agent communication:")
    print("  1. Simple direct messaging between agents")
    print("  2. LangGraph sequential workflow")
    print("  3. Multi-agent LangGraph workflow")
    print()
    
    # Run all demos
    await run_simple_agent_demo()
    await run_langgraph_workflow_demo()
    await run_multi_agent_workflow_demo()
    
    print("\n🎉 All Demos Complete!")
    print("Thank you for exploring Agent-to-Agent Communication with LangGraph!")

if __name__ == "__main__":
    asyncio.run(main())