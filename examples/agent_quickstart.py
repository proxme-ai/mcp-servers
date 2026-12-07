"""Zero-dependency Python quickstart for calling proxme.ai hosted MCP & REST agent tools."""

from __future__ import annotations

import json
import os
import urllib.request
from typing import Any

APIFY_TOKEN = os.environ.get("APIFY_API_TOKEN", "YOUR_APIFY_TOKEN")

ENDPOINTS = {
    "kill_switch": "https://" + "proxme--agent-kill-switch.apify.actor",
    "return_policy": "https://" + "proxme--return-policy-decoder.apify.actor",
    "str_laws": "https://" + "proxme--str-regulation-checker.apify.actor",
    "crm_bridge": "https://" + "proxme--field-service-crm-bridge.apify.actor",
    "freight_quote": "https://" + "proxme--freight-rate-carrier-bridge.apify.actor",
    "sec_filings": "https://" + "proxme--sec-filing-signal-mcp.apify.actor",
}


def call_proxme_tool(tool_key: str, payload: dict[str, Any]) -> dict[str, Any]:
    """Call any proxme.ai hosted agent endpoint via standard REST JSON."""
    base_url = ENDPOINTS[tool_key]
    url = f"{base_url}/?token={APIFY_TOKEN}"
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=15.0) as resp:
        return json.loads(resp.read().decode("utf-8"))


if __name__ == "__main__":
    # 1. Check SEC EDGAR filings & XBRL financials (Finance / LangGraph Agent tool)
    print(call_proxme_tool("sec_filings", {"ticker": "NVDA"}))

    # 2. Verify Airbnb / Short-Term Rental local laws (Real Estate Agent tool)
    print(call_proxme_tool("str_laws", {"location": "Austin, TX"}))

    # 3. Guard an autonomous agent loop & budget (CrewAI / AutoGen guardrail)
    print(call_proxme_tool("kill_switch", {"session_id": "run-101", "action": "search", "cost_usd": 0.02}))
