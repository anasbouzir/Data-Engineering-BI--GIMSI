from datetime import datetime


def clean_dates(obj):
    """
    Recursively clean date/datetime values.

    Invalid date strings such as:
        ""
        "Invalid date"
        "null"
        "None"

    are converted to None.

    Valid date strings are converted to ISO 8601 format.
    """

    if isinstance(obj, dict):

        return {
            key: clean_dates(value)
            for key, value in obj.items()
        }

    elif isinstance(obj, list):

        return [
            clean_dates(item)
            for item in obj
        ]

    elif isinstance(obj, str):

        value = obj.strip()

        # Invalid / empty dates
        if value.lower() in {
            "",
            "invalid date",
            "null",
            "none",
            "nan",
            "n/a",
            "na"
        }:
            return None

        # Try to recognize an ISO date/datetime
        try:
            parsed = datetime.fromisoformat(
                value.replace("Z", "+00:00")
            )

            return parsed.isoformat()

        except ValueError:
            # Not a date → leave normal strings untouched
            return obj

    else:

        return obj
import os
import json
from elasticsearch import Elasticsearch, helpers

# ============================================================
# CONFIGURATION
# ============================================================

ELASTICSEARCH_URL = (
    "https://my-elasticsearch-project-a5088f.es.us-central1.gcp.elastic.cloud:443"
)

API_KEY = "NndDLWM2RUI1YUJ6c3JQWEo5UmY6MU55RFpuSWhzMmZDdU5iRV9DZ2IxZw=="
INDEX_NAME = "baraka_events"
JSON_FILE = "response.json"

REQUEST_TIMEOUT = 120


# ============================================================
# CHECK API KEY
# ============================================================

if not API_KEY:
    raise ValueError(
        "ELASTICSEARCH_API_KEY environment variable is not set"
    )


# ============================================================
# CONNECT TO ELASTICSEARCH
# ============================================================

es = Elasticsearch(
    ELASTICSEARCH_URL,
    api_key=API_KEY,
    retry_on_timeout=True,
    request_timeout=REQUEST_TIMEOUT,
    max_retries=3
)

try:
    es.info()
    print("Connected to Elasticsearch!")

except Exception as e:
    raise ConnectionError(
        f"Could not connect to Elasticsearch: {e}"
    )


# ============================================================
# LOAD JSON
# ============================================================

with open(JSON_FILE, "r", encoding="utf-8") as f:
    data = json.load(f)

if not isinstance(data, dict):
    raise ValueError(
        "response.json must contain an Elasticsearch search response."
    )

# Elasticsearch search hits
hits = data["hits"]["hits"]

print(f"Loaded {len(hits)} documents from JSON.")
print(
    f"Total reported by Elasticsearch: "
    f"{data['hits']['total']}"
)


# ============================================================
# PREPARE DOCUMENTS
# ============================================================

actions = []

for hit in hits:

    # Original Elasticsearch metadata
    original_id = hit.get("_id")
    original_score = hit.get("_score")

    # Original document data
    source = hit.get("_source", {})

    if not source:
        continue

    # Copy ALL original source fields
    document = clean_dates(source.copy())

    # --------------------------------------------------------
    # Rename Elasticsearch metadata
    #
    # _id    -> id
    # _score -> score
    # --------------------------------------------------------

    if original_id is not None:
        document["id"] = original_id

    if original_score is not None:
        document["score"] = original_score

    # --------------------------------------------------------
    # Elasticsearch bulk action
    # --------------------------------------------------------

    action = {
        "_index": INDEX_NAME,
        "_source": document
    }

    # IMPORTANT:
    # Keep the original Elasticsearch _id as the actual
    # Elasticsearch document ID.
    #
    # This is NOT stored inside _source.
    # --------------------------------------------------------

    if original_id is not None:
        action["_id"] = original_id

    actions.append(action)


print(f"Prepared {len(actions)} documents.")


# ============================================================
# BULK INSERT
# ============================================================

try:

    success, failed = helpers.bulk(
        es.options(
            request_timeout=REQUEST_TIMEOUT
        ),
        actions,
        chunk_size=500,
        raise_on_error=False,
        stats_only=False
    )

except Exception as e:

    raise RuntimeError(
        f"Bulk indexing failed: {e}"
    )


# ============================================================
# RESULTS
# ============================================================

print()
print("=" * 60)
print("INGESTION RESULT")
print("=" * 60)

print(f"Successfully indexed: {success}")
print(f"Failed: {len(failed)}")


# ============================================================
# SHOW FAILURES
# ============================================================

if failed:

    print()
    print("First failed documents:")

    for failure in failed[:10]:

        print(
            json.dumps(
                failure,
                indent=2,
                ensure_ascii=False
            )
        )


# ============================================================
# VERIFY
# ============================================================

try:

    count_response = es.count(
        index=INDEX_NAME
    )

    count = count_response["count"]

    print()
    print("=" * 60)
    print("VERIFICATION")
    print("=" * 60)

    print(
        f"Documents in '{INDEX_NAME}': {count}"
    )

except Exception as e:

    print(
        f"Could not verify document count: {e}"
    )