# Extending Agents in the Demo

This guide shows how to create new agent types and integrate them into the existing demo framework.

## Creating a New Agent

To create a new agent, follow these steps:

### 1. Create the Agent Class

Create a new file in the `agents/` directory:

```python
# agents/translation_agent.py
from agents.base_agent import BaseAgent
from messages.models import Message
from typing import Optional
import asyncio

class TranslationAgent(BaseAgent):
    def __init__(self, name: str = "translation_agent"):
        super().__init__(name)
        self.supported_languages = ["en", "es", "fr", "de", "it"]
        
    async def process_message(self, message: Message) -> Optional[Message]:
        """
        Process translation requests.
        """
        try:
            if message.type == "request":
                text = message.content.get("text", "")
                target_lang = message.content.get("target_language", "en")
                
                # Simulate translation
                await asyncio.sleep(0.5)
                
                translated_text = f"[Translated to {target_lang}]: {text}"
                
                response_content = {
                    "original_text": text,
                    "translated_text": translated_text,
                    "source_language": "auto",
                    "target_language": target_lang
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
                self.logger.info(f"TranslationAgent received non-request message: {message.type}")
                return None
        except Exception as e:
            return await self.handle_error(e, "processing translation request")
```

### 2. Register the Agent

Add the agent to the AgentManager in `utils/agent_manager.py`:

```python
# In the create_default_agents method
from agents.translation_agent import TranslationAgent

def create_default_agents(self):
    """Create and register default agents."""
    agents = [
        ResearchAgent(),
        AnalysisAgent(),
        DecisionAgent(),
        CommunicationAgent(),
        TranslationAgent()  # Add this line
    ]
    
    for agent in agents:
        self.register_agent(agent)
```

### 3. Use the Agent

Send messages to the new agent:

```python
# In any part of your code where you have access to agent_manager
translation_request = {
    "text": "Hello, how are you?",
    "target_language": "es"
}

response = await agent_manager.send_message(
    "communication_agent",
    "translation_agent",
    translation_request,
    "request"
)
```

## Creating a New Workflow

To create a new LangGraph workflow:

### 1. Define the State

```python
# graphs/new_workflow.py
from typing import Annotated, Dict, Any
from langgraph.graph import StateGraph, END
from langgraph.graph.message import add_messages
from typing_extensions import TypedDict
from langchain_core.messages import AIMessage, HumanMessage

class NewWorkflowState(TypedDict):
    messages: Annotated[list, add_messages]
    current_phase: str
    result: Dict[str, Any]
```

### 2. Create the Workflow Class

```python
class NewWorkflow:
    def __init__(self):
        self.graph = StateGraph(NewWorkflowState)
        self._setup_graph()
        
    def _setup_graph(self):
        # Add nodes
        self.graph.add_node("start", self.start_node)
        self.graph.add_node("process", self.process_node)
        self.graph.add_node("finish", self.finish_node)
        
        # Add edges
        self.graph.add_edge("start", "process")
        self.graph.add_edge("process", "finish")
        self.graph.add_edge("finish", END)
        
        # Set entry point
        self.graph.set_entry_point("start")
        
    def start_node(self, state: NewWorkflowState) -> Dict[str, Any]:
        # Implementation here
        pass
        
    def process_node(self, state: NewWorkflowState) -> Dict[str, Any]:
        # Implementation here
        pass
        
    def finish_node(self, state: NewWorkflowState) -> Dict[str, Any]:
        # Implementation here
        pass
        
    def compile(self):
        return self.graph.compile()
```

### 3. Use the Workflow

```python
# In main.py or another file
from graphs.new_workflow import NewWorkflow

async def run_new_workflow_demo():
    workflow = NewWorkflow()
    app = workflow.compile()
    
    inputs = {
        "messages": [],
        "current_phase": "start",
        "result": {}
    }
    
    # Run the workflow
    for output in app.stream(inputs):
        for key, value in output.items():
            print(f"Phase: {key}")
```

## Best Practices

1. **Inherit from BaseAgent**: All agents should inherit from the BaseAgent class
2. **Handle Errors Gracefully**: Use the `handle_error` method for consistent error handling
3. **Log Activities**: Use the built-in logger for debugging and monitoring
4. **Keep Methods Async**: All agent methods should be asynchronous
5. **Return Messages**: Methods that process messages should return appropriate response messages
6. **Document Code**: Add docstrings to explain what each method does

## Testing New Agents

To test your new agent, you can add a test method to the AgentManager:

```python
async def test_translation_agent(self):
    """Test the translation agent."""
    if not self.agents:
        self.create_default_agents()
        
    translation_request = {
        "text": "Hello, world!",
        "target_language": "es"
    }
    
    response = await self.send_message(
        "communication_agent",
        "translation_agent",
        translation_request,
        "request"
    )
    
    if response:
        print(f"Translation: {response.content}")
    else:
        print("No response from translation agent")
```

Then call this method from the main function in `main.py`.