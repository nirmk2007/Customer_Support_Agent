from typing import Literal
from pydantic import BaseModel, Field

class TicketClassification(BaseModel):
    category: Literal["Billing", "Technical", "order","account", "General"] = Field(
                      description="main category of the support ticket")
    intent:Literal[
        "Refund_request", 
        "Payment Issue", 
        "bug_report", 
        "password_reset", 
        "order_status",
        "account_access",
        "compliant",
        "general_question",
         "Other"] = Field(description="cusytomer Intent")

    priority: Literal["High", "Medium", "Low","urgent"] = Field(description="urgency of the ticket")
    sentiment: Literal["Positive", "Negative", "Neutral","frustrated"] = Field(description="customer sentiment")
    confidence: float = Field(description="confidence form 0 to 1")
    rationale: str = Field(description="short explanation for the classification")


class ResolutionDecision(BaseModel):
    """Structured resolution drafted by the LLM."""
    # model docstring: describes purpose

    draft_response: str = Field(description="Draft customer response")
    # the text the LLM suggests to send to the customer

    needs_escalation: bool = Field(
        description="Whether this case should be escalated"
    )
    # boolean indicating whether it must be passed to a human

    escalation_reason: str = Field(
        description="Why escalation is needed, if any"
    )
    # explanation of why escalation is recommended

    confidence: float = Field(description="Confidence from 0 to 1")
    # how confident the LLM is in this resolution
