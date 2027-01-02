from typing import Literal

from pydantic import BaseModel, Field


class Sentiment(BaseModel):
    label: Literal["positive", "negative", "neutral"]
    score: float = Field(ge=-1.0, le=1.0)
