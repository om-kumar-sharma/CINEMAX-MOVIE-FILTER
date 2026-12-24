"""Persistent, privacy-conscious counters for successful movie searches.

Only normalized search titles and aggregate counts are stored; Telegram user IDs,
message contents, and file identifiers are never recorded here.
"""
import re
from datetime import datetime, timezone

from database._mongo import run, sync_client
from database.multi_db import MultiDatabase
from info import DATABASE_NAME, DATABASE_URIS

_stats_db = MultiDatabase(DATABASE_NAME, asynchronous=True)
_stats = _stats_db["cinemax_search_stats"]
_index_ready = False


def _normalize(query):
    return " ".join(str(query or "").casefold().split())[:120]


async def record_search(query):
    """Increment one successful search. Called once per completed search, not per page."""
    global _index_ready
    normalized = _normalize(query)
    if not normalized:
        return
    if not _index_ready:
        try:
            await _stats.create_index([("count", -1)], background=True)
        except Exception:
            # The counter still works without the optional sort index.
            pass
        _index_ready = True
    await _stats.update_one(
        {"_id": normalized},
        {
            "$setOnInsert": {"query": normalized},
            "$inc": {"count": 1},
            "$set": {"updated_at": datetime.now(timezone.utc)},
        },
        upsert=True,
    )


def _read_top_searches(limit):
    totals = {}
    for uri in DATABASE_URIS:
        collection = sync_client(uri)[DATABASE_NAME]["cinemax_search_stats"]
        for item in collection.find({}, {"query": 1, "count": 1}).sort("count", -1).limit(limit):
            key = item.get("_id")
            if not key:
                continue
            row = totals.setdefault(key, {"query": item.get("query", key), "count": 0})
            row["count"] += int(item.get("count", 0))
    return sorted(totals.values(), key=lambda row: (-row["count"], row["query"]))[:limit]


async def get_top_searches(limit=10):
    """Return the most frequently searched successful titles across configured DB URIs."""
    return await run(_read_top_searches, max(1, min(int(limit), 20)))
