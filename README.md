# proxme.ai — Production MCP Servers & Deterministic Guardrails for AI Agents

**Hosted Model Context Protocol (MCP) servers and REST APIs built for autonomous AI agents (Claude Desktop, Cursor, Windsurf, LangGraph, CrewAI, and OpenAI Agents SDK).**

Zero local installation required—connect directly via Streamable HTTP (`POST /mcp`) using your Apify API token.

---

## Available MCP Servers

1. **Agent Kill-Switch & Loop Breaker (`proxme/agent-kill-switch`)**
   - **MCP Endpoint:** `proxme--agent-kill-switch.apify.actor/mcp`
   - **Apify Store:** `https://apify.com`
   - **Capability:** Infinite-loop detection, rolling RPM rate limiting, and hard USD budget circuit-breaker.

2. **E-Commerce Return & Warranty Decoder (`proxme/return-policy-decoder`)**
   - **MCP Endpoint:** `proxme--return-policy-decoder.apify.actor/mcp`
   - **Apify Store:** `https://apify.com`
   - **Capability:** Extracts return windows, restocking fees, free return shipping, and warranty terms into structured JSON.

3. **Short-Term Rental (Airbnb/VRBO) Law Checker (`proxme/str-regulation-checker`)**
   - **MCP Endpoint:** `proxme--str-regulation-checker.apify.actor/mcp`
   - **Apify Store:** `https://apify.com`
   - **Capability:** Returns U.S. municipal STR legality, primary-residence rules, night caps, permits, and occupancy taxes.

4. **Field-Service & Clinic CRM Bridge (`proxme/field-service-crm-bridge`)**
   - **MCP Endpoint:** `proxme--field-service-crm-bridge.apify.actor/mcp`
   - **Apify Store:** `https://apify.com`
   - **Capability:** Normalizes bookings, phone formats, and work orders for ServiceTitan, Jobber, Housecall Pro, Mindbody, and Dentrix.

5. **Freight Spot Rate & USDOT Carrier Bridge (`proxme/freight-rate-carrier-bridge`)**
   - **MCP Endpoint:** `proxme--freight-rate-carrier-bridge.apify.actor/mcp`
   - **Apify Store:** `https://apify.com`
   - **Capability:** Quotes U.S. truckload spot rates (Dry Van, Reefer, Flatbed), fuel surcharges, and verifies FMCSA USDOT status.
  
6. **SEC EDGAR Filing & XBRL Financial Signal Server (`proxme/sec-filing-signal-mcp`)**
   - **MCP Endpoint:** `proxme--sec-filing-signal-mcp.apify.actor/mcp`
   - **Apify Store:** `https://apify.com`
   - **Capability:** Queries official U.S. SEC EDGAR JSON APIs in real time for latest 10-K, 10-Q, 8-K, Form 4 insider filings, and verified XBRL revenue, net income, and cash metrics.


---

## Quickstart: `mcp.json` (Claude Desktop, Cursor, Windsurf)

Add any or all of the servers below to your `mcp.json` / `claude_desktop_config.json` (prepend `https://` and replace `YOUR_APIFY_TOKEN` with your Apify API token):

```json
{
  "mcpServers": {
    "proxme-agent-kill-switch": {
      "url": "proxme--agent-kill-switch.apify.actor/mcp?token=YOUR_APIFY_TOKEN"
    },
    "proxme-return-policy-decoder": {
      "url": "proxme--return-policy-decoder.apify.actor/mcp?token=YOUR_APIFY_TOKEN"
    },
    "proxme-str-regulation-checker": {
      "url": "proxme--str-regulation-checker.apify.actor/mcp?token=YOUR_APIFY_TOKEN"
    },
    "proxme-field-service-crm-bridge": {
      "url": "proxme--field-service-crm-bridge.apify.actor/mcp?token=YOUR_APIFY_TOKEN"
    },
    "proxme-freight-rate-carrier-bridge": {
      "url": "proxme--freight-rate-carrier-bridge.apify.actor/mcp?token=YOUR_APIFY_TOKEN"
    },
    "proxme-sec-filing-signal-mcp": {
      "url": "proxme--sec-filing-signal-mcp.apify.actor/mcp?token=YOUR_APIFY_TOKEN"
    }
  }
}
