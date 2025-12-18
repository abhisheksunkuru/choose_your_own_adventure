from typing import Optional,Dict,List,Any
from pydantic import BaseModel,Field

class StoryOptionLLM(BaseModel):
    text: str = Field(description="the text of the option show to the user")
    nextNode: Dict[str, Any] = Field(description="the next node content and its options")

class StoryNodeLLM(BaseModel):
    content: str = Field(description="the main content of the story node")
    isEnding: bool = Field(description="whether this node is ending node or not")
    isWinningEnding: bool = Field(description="whethere this node is winning ending node")
    options: Optional[List[StoryOptionLLM]] = Field(description="the options for this node", default=None)

class StoryLLMResponse(BaseModel):
    title: str = Field(description="the title of the story")
    rootNode: StoryNodeLLM = Field(description="the root node of the story")