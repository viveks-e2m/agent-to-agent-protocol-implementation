# Agent-to-Agent Communication Demo with LangGraph

This project demonstrates how to implement agent-to-agent communication using LangGraph. The demo showcases multiple agents working together to solve complex tasks through message passing and coordination.

## Project Structure

- `agents/` - Contains all agent implementations
- `graphs/` - Contains LangGraph workflow definitions
- `messages/` - Contains message models and protocols
- `utils/` - Contains utility functions
- `main.py` - Entry point for the demonstration
- `requirements.txt` - Python dependencies

## Features

1. **Multiple Agent Types**:
   - Research Agent: Gathers information from various sources
   - Analysis Agent: Analyzes data and generates insights
   - Decision Agent: Makes decisions based on analysis
   - Communication Agent: Handles inter-agent messaging

2. **LLM Integration**:
   - All agents use LLMs for intelligent processing
   - Automatic switching between real and mock LLMs
   - Support for environment-based API key configuration
   - Customizable prompts for each agent type
   - Support for multiple LLM providers

3. **LangGraph Workflows**:
   - Sequential workflows
   - Parallel processing
   - Conditional branching
   - State management

4. **Communication Protocols**:
   - Direct messaging
   - Broadcast messaging
   - Request-response patterns
   - Event-driven communication

## Getting Started

1. Create a virtual environment (optional but recommended):
   ```
   python3 -m venv a2a_demo_env
   source a2a_demo_env/bin/activate  # On Windows: a2a_demo_env\Scripts\activate
   ```

2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Set up your OpenAI API key:
   - Copy the `.env.example` file to `.env`:
     ```
     cp .env.example .env
     ```
   - Edit the `.env` file and replace `your-openai-api-key-here` with your actual OpenAI API key
   - Alternatively, you can set the environment variable directly:
     ```
     export OPENAI_API_KEY='your-api-key-here'
     ```

4. Run the demonstration:
   ```
   python main.py
   ```

## Examples

The demo includes several scenarios:
1. Simple request-response between two agents
2. Multi-agent collaboration for research and analysis
3. Dynamic agent creation and communication
4. Error handling and recovery in agent communication

## Documentation

- [Demo Guide](DEMO_GUIDE.md) - How to run and understand the demo
- [Extending Agents](EXTENDING_AGENTS.md) - How to create new agent types
- [LLM Integration](LLM_INTEGRATION.md) - How LLMs are integrated and used

## Requirements

- Python 3.8 or higher
- LangGraph
- LangChain
- OpenAI Python package
- Other dependencies listed in requirements.txt