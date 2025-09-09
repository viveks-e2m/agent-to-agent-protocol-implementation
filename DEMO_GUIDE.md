# Agent-to-Agent Communication Demo Guide

This guide explains how to run and understand the Agent-to-Agent Communication demo using LangGraph.

## Project Overview

This demo showcases three different approaches to agent-to-agent communication:

1. **Simple Direct Messaging** - Basic agent-to-agent communication
2. **LangGraph Sequential Workflow** - Coordinated workflow with defined steps
3. **Multi-Agent LangGraph Workflow** - Complex workflow with multiple agents

## Running the Demo

To run the demo, simply execute:

```bash
python3 main.py
```

## Understanding the Components

### 1. Simple Agent Communication

This demo shows basic messaging between agents:
- Research Agent: Provides information on topics
- Analysis Agent: Analyzes data and provides insights
- Decision Agent: Makes decisions based on input
- Communication Agent: Handles message routing

### 2. LangGraph Sequential Workflow

This demonstrates a linear workflow where each step depends on the previous one:
1. Research phase
2. Analysis phase
3. Decision phase
4. Communication phase

### 3. Multi-Agent LangGraph Workflow

This shows a more complex workflow with multiple agents working in parallel:
1. Initialization
2. Coordination
3. Execution
4. Consolidation
5. Finalization

## Code Structure

```
├── agents/                 # Agent implementations
│   ├── base_agent.py       # Base agent class
│   ├── research_agent.py   # Research agent
│   ├── analysis_agent.py   # Analysis agent
│   ├── decision_agent.py   # Decision agent
│   └── communication_agent.py # Communication coordinator
├── graphs/                 # LangGraph workflow definitions
│   ├── agent_workflow.py   # Simple sequential workflow
│   └── multi_agent_workflow.py # Complex multi-agent workflow
├── messages/               # Message models (not used in current version)
├── utils/                  # Utility functions
│   └── agent_manager.py    # Agent management
├── main.py                 # Main entry point
├── requirements.txt        # Python dependencies
├── README.md              # Project overview
└── DEMO_GUIDE.md          # This file
```

## Customizing the Demo

You can modify the agents' behavior by editing:
- `agents/research_agent.py` - Change knowledge base or research logic
- `agents/analysis_agent.py` - Modify analysis algorithms
- `agents/decision_agent.py` - Adjust decision criteria
- `graphs/agent_workflow.py` - Change workflow steps
- `graphs/multi_agent_workflow.py` - Modify multi-agent workflow

## Key Concepts Demonstrated

1. **Message Passing** - Agents communicate through structured messages
2. **State Management** - Each agent maintains its own state
3. **Workflow Orchestration** - LangGraph manages complex workflows
4. **Error Handling** - Agents handle errors gracefully
5. **Broadcasting** - Messages can be sent to multiple agents

## Extending the Demo

To add new agents:
1. Create a new agent class that inherits from BaseAgent
2. Implement the `process_message` method
3. Register the agent in the AgentManager
4. Add the agent to relevant workflows

To add new workflows:
1. Create a new workflow class in the `graphs/` directory
2. Define the graph structure with nodes and edges
3. Implement node functions
4. Call the workflow from `main.py`