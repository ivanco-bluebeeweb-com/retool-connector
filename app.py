"""Extension declaration, capabilities, health check for Retool Connector."""
from __future__ import annotations
import json
from imperal_sdk import ChatExtension, Extension

ext = Extension(
    "retool-connector",
    version="0.1.0",
    display_name="Retool",
    icon="icon.svg",
    capabilities=["retool:manage"],
    description="Official Imperal connector for Retool (C30. Email Marketing & Newsletter). Manage operations securely."
)

chat = ChatExtension(ext)

# Declared secrets (migrated from imperal.json for SDK 6.21.0 build parity)
ext.secret(name='retool_connector_connections', description='Stored encrypted connections and credentials for retool-connector', required=False)

@ext.health_check
async def health_check(ctx) -> dict:
    raw = await ctx.secrets.get("retool_connections")
    try:
        count = len(json.loads(raw)) if raw else 0
    except Exception:
        count = 0
    return {
        "healthy": True,
        "detail": f"{count} Retool connection(s) configured." if count else "Not connected yet."
    }
