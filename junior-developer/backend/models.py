from pydantic import BaseModel

class Source(BaseModel):
    id: str
    title: str
    source: str
    favicon_url: str | None = None

class Data(BaseModel):
    category: str
    sources: list[Source]
    content: str