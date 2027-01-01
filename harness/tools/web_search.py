"""Web search tool: knowledge injection via Tavily's LLM-optimized search API.

Fills the temporal knowledge gap named in Lesson 6.1 — things the model
doesn't know because they happened after its training cutoff, or moving-
target facts that need verification.
"""

import os
import ssl

import requests
import truststore
from requests.adapters import HTTPAdapter
from tavily import TavilyClient

from harness.config import WEB_SEARCH_MAX_RESULTS
from harness.tools.registry import tool


class _TruststoreAdapter(HTTPAdapter):
    """Verify HTTPS connections against the operating system's certificates."""

    # Come in harness/model_selector.py: requests userebbe solo i certificati
    # di certifi, che non includono quelli installati in Windows (es. da un
    # antivirus o da un proxy che ispeziona il traffico HTTPS).
    def init_poolmanager(self, *args, **kwargs):
        kwargs["ssl_context"] = truststore.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
        return super().init_poolmanager(*args, **kwargs)


def _format_results(response: dict, query: str) -> str:
    """Turn Tavily's JSON response into markdown-ish text for the model.

    Structure: the LLM-generated answer summary at the top (usually the
    direct answer), then a numbered list of ranked sources with title,
    URL, and snippet.
    """
    # Step 1: estrae la sintesi. Il campo `answer` di Tavily è generato da un
    # LLM a partire dai primi risultati: spesso risponde già alla domanda.
    answer = response.get("answer") or "(no answer synthesized)"

    # Step 2: estrae l'elenco ordinato delle fonti. Ogni risultato contiene
    # titolo, url, content (l'estratto) e un punteggio di pertinenza.
    results = response.get("results") or []

    # Step 3: costruisce il testo finale: prima l'intestazione, poi la
    # sintesi, infine ogni fonte come blocco numerato.
    lines = [f"### Web search results for: {query}", "", "**Answer:**", answer, ""]

    if results:
        lines.append("**Sources:**")
        for i, result in enumerate(results, start=1):
            title = result.get("title", "(untitled)")
            url = result.get("url", "")
            content = result.get("content", "").strip()
            lines.append(f"{i}. **{title}** — {url}")
            if content:
                lines.append(f"{content}")
            lines.append("")
    else:
        lines.append("(no sources returned)")

    return "\n".join(lines)


# La docstring resta in inglese perché è la descrizione del tool letta dal LLM.
@tool
def web_search(query: str, max_results: int = None) -> str:
    """Search the web for current information and return ranked results.

    Use this when the answer requires information the model wouldn't know
    from training — post-cutoff events, current software versions, recent
    releases, moving-target facts (prices, availability, official
    announcements). Also useful for verifying claims where accuracy
    matters.

    Do NOT use for information the model reliably knows (well-established
    facts, general programming knowledge), for things in the workspace
    (read the files instead), or for things in AGENTS.md (already in
    context). Search consumes API quota and adds latency; use it when it
    earns its place.

    Args:
        query: A specific, focused search query. Prefer natural phrasing
            over keyword-stuffing ("what version is the current node LTS"
            works better than "node lts version current").
        max_results: How many source results to return. Defaults to 5.
            Use fewer for narrow lookups, more for broader research.

    Returns:
        Formatted text with an answer summary followed by the ranked
        source list. Each source has title, URL, and a snippet.
    """
    # Step 1: se il modello non indica max_results, usa il valore predefinito
    # di harness/config.py.
    if max_results is None:
        max_results = WEB_SEARCH_MAX_RESULTS

    # Step 2: verifica che la chiave API sia presente. Un messaggio chiaro è
    # più utile di un generico errore di autenticazione della libreria.
    api_key = os.environ.get("TAVILY_API_KEY")
    if not api_key:
        return (
            "[web_search error] TAVILY_API_KEY is not set. Get a key at "
            "tavily.com (free tier: 1000 requests/month) and add it to "
            "your .env file as: TAVILY_API_KEY=tvly-your-key-here"
        )

    # Step 3: esegue la ricerca. include_answer=True chiede a Tavily di
    # sintetizzare una risposta a partire dai primi risultati.
    try:
        with requests.Session() as session:
            session.mount("https://", _TruststoreAdapter())
            client = TavilyClient(api_key=api_key, session=session)
            response = client.search(
                query=query,
                max_results=max_results,
                include_answer=True,
            )
    except Exception as e:
        # Qualsiasi errore (rete, limite di richieste, risposta non valida)
        # torna come testo, così il modello può reagire ed eventualmente
        # riprovare.
        return f"[web_search error] Search failed: {e}"

    # Step 4: formatta e restituisce il risultato.
    return _format_results(response, query)
