from pydantic import BaseModel
from typing import Any, Dict, List, Optional
from enum import Enum
import uuid
from datetime import datetime

class MessageType(Enum):
    REQUEST = "request"
    RESPONSE = "response"
    BROADCAST = "broadcast"
    EVENT = "event"
    ERROR = "error"

class Message(BaseModel):
    id: str = str(uuid.uuid4())
    type: MessageType
    sender: str
    recipient: Optional[str] = None
    content: Any
    timestamp: datetime = datetime.now()
    metadata: Dict[str, Any] = {}
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }

class AgentState(BaseModel):
    messages: List[Message] = []
    current_task: Optional[str] = None
    context: Dict[str, Any] = {}
    completed: bool = False
    
    def add_message(self, message: Message):
        self.messages.append(message)
        
    def get_messages_from(self, sender: str) -> List[Message]:
        return [msg for msg in self.messages if msg.sender == sender]
        
    def get_messages_to(self, recipient: str) -> List[Message]:
        return [msg for msg in self.messages if msg.recipient == recipient]