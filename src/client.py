import os
import requests
from dotenv import load_dotenv

load_dotenv()

SUBGRAPH_URL = os.getenv("POLYMARKET_SUBGRAPH_URL")

def run_query(query: str, variables: dict = None):
    response = requests.post(
        SUBGRAPH_URL,
        json={"query": query, "variables": variables or {}}
    )
    response.raise_for_status()

    result = response.json()

    if "errors" in result:
        raise Exception(result["errors"])

    return result["data"]
