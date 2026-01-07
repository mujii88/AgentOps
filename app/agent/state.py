from pydantic import BaseModel
from typing import List,Optional

class AgentState(BaseModel):
    thread : set
    Task: str
    messages: List[str]=[]

    current_step: Optional[str]=None

    retries: int=0
    max_retries: int=5

    status: str="idle"