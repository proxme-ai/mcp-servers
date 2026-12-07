# proxme.ai — Hosted MCP Servers & Agent Starter Packs

**Production Model Context Protocol (MCP) servers and REST APIs built for autonomous AI agents (Claude Desktop, Cursor, Windsurf, LangGraph, CrewAI, and OpenAI Agents SDK).**

Zero local installation required—prepend `https://` and append `?token=YOUR_APIFY_TOKEN` to connect directly via Streamable HTTP (`POST /mcp`).

---

## Agent Starter Packs by Use Case

### 1. Finance & Quant Research Agents
- **SEC EDGAR Filing & XBRL Financial Signal Server (`proxme/sec-filing-signal-mcp`)**
  - **MCP Endpoint:** `proxme--sec-filing-signal-mcp.apify.actor/mcp`
  - **Capability:** Real-time U.S. SEC EDGAR filings (`10-K`, `10-Q`, `8-K`, `Form 4` insider trades) and verified XBRL Revenue, Net Income, and Cash metrics for any stock ticker.

### 2. Real Estate & Hospitality Underwriting Agents
- **Short-Term Rental (Airbnb/VRBO) Law Checker (`proxme/str-regulation-checker`)**
  - **MCP Endpoint:** `proxme--str-regulation-checker.apify.actor/mcp`
  - **Capability:** Instant municipal STR legality, primary-residence rules, night caps, permits, and occupancy tax rates across 47 major U.S. metro & vacation markets.

### 3. Autonomous Agent Safety & E-Commerce Guardrails
- **Agent Kill-Switch & Loop Breaker (`proxme/agent-kill-switch`)**
  - **MCP Endpoint:** `proxme--agent-kill-switch.apify.actor/mcp`
  - **Capability:** Infinite-loop detection, rolling RPM rate limiting, and hard USD budget circuit-breaker.
- **E-Commerce Return & Warranty Decoder (`proxme/return-policy-decoder`)**
  - **MCP Endpoint:** `proxme--return-policy-decoder.apify.actor/mcp`
  - **Capability:** Extracts return windows, restocking fees, free return shipping, and warranty terms into structured JSON.
  - **Shared Cross-Agent Trust & Prompt-Injection Registry (`proxme/agent-trust-registry-mcp`)**
  - **MCP Endpoint:** `proxme--agent-trust-registry-mcp.apify.actor/mcp`
  - **Capability:** Persistent cross-agent reputation blacklist, DNS/spoof checks, and prompt-injection defense for URLs, domains, emails, and MCP endpoints.


### 4. SMB Voice AI & Freight Logistics Operations
- **Field-Service & Clinic CRM Bridge (`proxme/field-service-crm-bridge`)**
  - **MCP Endpoint:** `proxme--field-service-crm-bridge.apify.actor/mcp`
  - **Capability:** Normalizes bookings, phone formats, and work orders for ServiceTitan, Jobber, Housecall Pro, Mindbody, and Dentrix.
- **Freight Spot Rate & USDOT Carrier Bridge (`proxme/freight-rate-carrier-bridge`)**
  - **MCP Endpoint:** `proxme--freight-rate-carrier-bridge.apify.actor/mcp`
  - **Capability:** Quotes U.S. truckload spot rates (Dry Van, Reefer, Flatbed), fuel surcharges, and verifies FMCSA USDOT status.

---

## Quickstart: `mcp.json` (All 6 Servers)

Add any or all of the servers below to your `mcp.json` / `claude_desktop_config.json` (prepend `https://` and replace `YOUR_APIFY_TOKEN` with your Apify API token):

```json
{
  "mcpServers": {
    "proxme-sec-filing-signal-mcp": {
      "url": "proxme--sec-filing-signal-mcp.apify.actor/mcp?token=YOUR_APIFY_TOKEN"
    },
    "proxme-str-regulation-checker": {
      "url": "proxme--str-regulation-checker.apify.actor/mcp?token=YOUR_APIFY_TOKEN"
    },
    "proxme-agent-kill-switch": {
      "url": "proxme--agent-kill-switch.apify.actor/mcp?token=YOUR_APIFY_TOKEN"
    },
    "proxme-return-policy-decoder": {
      "url": "proxme--return-policy-decoder.apify.actor/mcp?token=YOUR_APIFY_TOKEN"
    },
    "proxme-field-service-crm-bridge": {
      "url": "proxme--field-service-crm-bridge.apify.actor/mcp?token=YOUR_APIFY_TOKEN"
    },
    "proxme-freight-rate-carrier-bridge": {
      "url": "proxme--freight-rate-carrier-bridge.apify.actor/mcp?token=YOUR_APIFY_TOKEN"
    },
    "proxme-agent-trust-registry-mcp": {
      "url": "proxme--agent-trust-registry-mcp.apify.actor/mcp?token=YOUR_APIFY_TOKEN"
    }
  }
}
---

## Python Quickstart & Machine-Readable Discovery
- **Python Client Example:** See [`examples/agent_quickstart.py`](examples/agent_quickstart.py) for a zero-dependency REST client.
- **AI Crawler Manifest:** See [`llms.txt`](llms.txt).
- **Apify Store Profile:** `https://apify.com`
