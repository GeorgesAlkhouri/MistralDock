"""Prompts and JSON schemas for the three allowed metadata fields."""

from __future__ import annotations

from typing import Any, Literal

from mistralai.extra import response_format_from_pydantic_model
from pydantic import ConfigDict, Field, create_model

from mistraldock.services.validation import TITLE_MAX_LENGTH, TITLE_MIN_LENGTH

_TITLE_LANGUAGE_RULE = "title: write it in the language of the document; do not translate it."
_TITLE_LENGTH_RULE = (
    f"title must be {TITLE_MIN_LENGTH} to {TITLE_MAX_LENGTH} characters long, ideally under 80; "
    "a title outside these bounds is rejected."
)


def metadata_response_format(vocabulary: list[str]) -> Any:
    """Build an SDK-compatible strict schema from current Paperless tags."""
    tag_type = str if not vocabulary else Literal.__getitem__(tuple(vocabulary))
    metadata_model = create_model(
        "PaperlessDocumentMetadata",
        __config__=ConfigDict(extra="forbid"),
        title=(str, Field(min_length=TITLE_MIN_LENGTH, max_length=TITLE_MAX_LENGTH)),
        created=(str | None, ...),
        tags=(list[tag_type], ...),
    )
    return response_format_from_pydantic_model(metadata_model)


def annotation_prompt(vocabulary: list[str]) -> str:
    return "\n".join(
        [
            "Extract only title, created and tags as JSON matching the given schema.",
            "title: short, archive-ready title derived from the content; use sender/organization, document type and period/subject; do not copy a generic heading such as 'Ihre Rechnung'.",
            _TITLE_LANGUAGE_RULE,
            _TITLE_LENGTH_RULE,
            "created: the document's business date (issue, invoice, contract or similar) as YYYY-MM-DD; never the scan, upload or processing date; null if uncertain.",
            "tags: zero, one or more matching names taken only from the allowed list; never invent names.",
            f"Allowed Paperless tags: {vocabulary!r}",
        ]
    )


def consolidation_prompt(vocabulary: list[str]) -> str:
    return "\n".join(
        [
            "Consolidate the ordered metadata candidates from parts of a single document.",
            "Return only title, created and tags in the given JSON schema.",
            "Choose one archive-ready title for the whole document, a business date or null, and only matching tags from the allowed list.",
            _TITLE_LANGUAGE_RULE,
            _TITLE_LENGTH_RULE,
            f"Allowed Paperless tags: {vocabulary!r}",
        ]
    )
