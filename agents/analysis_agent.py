from agents.base_agent import BaseAgent
from messages.models import Message
from typing import Optional, Dict, Any
import asyncio
import json

class AnalysisAgent(BaseAgent):
    def __init__(self, name: str = "analysis_agent"):
        super().__init__(name)
        self.analysis_models = {
            "sentiment": self._sentiment_analysis,
            "trend": self._trend_analysis,
            "summary": self._summarize
        }
        
    async def process_message(self, message: Message) -> Optional[Message]:
        """
        Process analysis requests and return insights.
        """
        try:
            if message.type == "request":
                analysis_type = message.content.get("type", "")
                data = message.content.get("data", {})
                
                if analysis_type in self.analysis_models:
                    result = await self.analysis_models[analysis_type](data)
                    response_content = {
                        "analysis_type": analysis_type,
                        "result": result,
                        "confidence": 0.85
                    }
                else:
                    response_content = {
                        "analysis_type": analysis_type,
                        "result": f"Analysis of {analysis_type} completed",
                        "confidence": 0.7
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
                self.logger.info(f"AnalysisAgent received non-request message: {message.type}")
                return None
        except Exception as e:
            return await self.handle_error(e, "processing analysis request")
            
    async def _sentiment_analysis(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Perform sentiment analysis on provided data.
        """
        await asyncio.sleep(0.5)  # Simulate processing time
        # Simple sentiment analysis simulation
        text = str(data.get("text", ""))
        positive_words = ["good", "great", "excellent", "amazing", "wonderful"]
        negative_words = ["bad", "terrible", "awful", "horrible", "disappointing"]
        
        positive_count = sum(1 for word in positive_words if word in text.lower())
        negative_count = sum(1 for word in negative_words if word in text.lower())
        
        if positive_count > negative_count:
            sentiment = "positive"
        elif negative_count > positive_count:
            sentiment = "negative"
        else:
            sentiment = "neutral"
            
        return {
            "sentiment": sentiment,
            "score": (positive_count - negative_count) / max(len(text.split()), 1),
            "details": {
                "positive_words_found": positive_count,
                "negative_words_found": negative_count
            }
        }
        
    async def _trend_analysis(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Perform trend analysis on provided data.
        """
        await asyncio.sleep(0.7)  # Simulate processing time
        # Simple trend analysis simulation
        values = data.get("values", [])
        if len(values) < 2:
            trend = "insufficient_data"
        else:
            diff = values[-1] - values[0]
            if diff > 0:
                trend = "increasing"
            elif diff < 0:
                trend = "decreasing"
            else:
                trend = "stable"
                
        return {
            "trend": trend,
            "change": diff if len(values) >= 2 else 0,
            "percentage_change": (diff / values[0] * 100) if len(values) >= 2 and values[0] != 0 else 0
        }
        
    async def _summarize(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Summarize provided text data.
        """
        await asyncio.sleep(0.3)  # Simulate processing time
        text = str(data.get("text", ""))
        sentences = text.split(".")
        word_count = len(text.split())
        
        # Simple summarization - take first and last sentences
        summary = ""
        if len(sentences) > 0:
            summary = sentences[0] + "."
            if len(sentences) > 1:
                summary += ".." + sentences[-1] if sentences[-1] else ""
                
        return {
            "summary": summary.strip(),
            "word_count": word_count,
            "sentence_count": len(sentences),
            "compression_ratio": len(summary) / len(text) if len(text) > 0 else 0
        }