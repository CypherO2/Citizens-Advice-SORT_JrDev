import json
import re
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from models import Data
from pathlib import Path
from urllib.parse import urlparse


app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins, adjust as necessary
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods, adjust as necessary
    allow_headers=["*"],  # Allows all headers, adjust as necessary
)

def replace_references(content: str, sources: list) -> str:
    for item in sources:
        html_link = (
            f'<a href="{item.source}" target="_blank">'
            f'<img src="{item.favicon_url}" alt="{item.title}" width="13" height="13" '
            f'style="display:inline;vertical-align:top;margin-right:4px;background-color:rgba(255,255,255,0.5);border-radius:5px;" />'
            f'</a>'
        )
        content = content.replace(f"<ref>{item.id}</ref>", html_link)
    return content


def get_favicon_url(source_url: str):
    parsed = urlparse(source_url)
    return f"{parsed.scheme}://{parsed.netloc}/favicon.ico"


@app.get("/data", response_model=list[Data])
def get_data() -> list[Data]:
    data = Path("data/mock.json").read_text(encoding="utf-8")
    list_of_data = [Data.model_validate(item) for item in json.loads(data)]

    # Extract references from content
    for data_item in list_of_data:
        for source in data_item.sources:
            favicon_url = get_favicon_url(source.source)
            source.favicon_url = favicon_url if favicon_url else None

        # replace references in content with HTML links
        data_item.content = replace_references(data_item.content, data_item.sources)

    # print(f"Retrieved and processed {len(list_of_data)} items from mock data.") - Test
    return list_of_data
