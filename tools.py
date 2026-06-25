from dotenv import load_dotenv
load_dotenv()
from rich import print
from langchain.tools import tool
import requests
from langchain_groq import ChatGroq



import os
from tavily import TavilyClient
from bs4 import BeautifulSoup


tavily=TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

@tool
def web_search(query:str)->str:
    '''search the web for recent and reliable informaaion on a topic return titles,url and snippets'''
    results= tavily.search(query=query,max_results=5)
    out=[]
    for result in results["results"]:
        out.append(
            f"title:{result['title']}\n url:{result['url']}\n content:{result['content']}"
        )
    return "\n-----------\n".join(out)



@tool
def fetch_page(url: str) -> str:
    '''fetch a webpage by url and return its main readable text content'''
    try:
        headers = {"User-Agent": "Mozilla/5.0"}
        resp = requests.get(url, headers=headers, timeout=10)
        resp.raise_for_status()
    except requests.RequestException as e:
        return f"Failed to fetch {url}: {e}"

    soup = BeautifulSoup(resp.text, "html.parser")
    for tag in soup(["script", "style", "nav", "footer", "header", "noscript"]):
        tag.decompose()

    text = soup.get_text(separator=" ", strip=True)
    return text[:5000]  # truncate to keep it manageable for the LLM