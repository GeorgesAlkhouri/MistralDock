"""Prompts and JSON schemas for the three allowed metadata fields."""

from __future__ import annotations

from typing import Any, Literal

from mistralai.extra import response_format_from_pydantic_model
from pydantic import ConfigDict, Field, create_model

from mistraldock.services.validation import TITLE_MAX_LENGTH, TITLE_MIN_LENGTH

_TITLE_LENGTH_RULE = (
    f"title muss {TITLE_MIN_LENGTH} bis {TITLE_MAX_LENGTH} Zeichen lang sein, möglichst unter 80; "
    "ein Titel außerhalb dieser Grenzen wird verworfen."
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
            "Extrahiere ausschließlich title, created und tags als JSON nach dem vorgegebenen Schema.",
            "title: kurzer archivtauglicher Titel aus dem Inhalt; nutze Absender/Organisation, Dokumentart und Zeitraum/Gegenstand; übernimm keine generische Überschrift wie 'Ihre Rechnung'.",
            _TITLE_LENGTH_RULE,
            "created: fachliches Ausstellungs-, Rechnungs-, Vertrags- oder vergleichbares Dokumentdatum als YYYY-MM-DD; nie Scan-, Upload- oder Verarbeitungsdatum; bei Unsicherheit null.",
            "tags: null, ein oder mehrere fachlich passende Namen ausschließlich aus der erlaubten Liste; erfinde keine Namen.",
            f"Erlaubte Paperless-Tags: {vocabulary!r}",
        ]
    )


def consolidation_prompt(vocabulary: list[str]) -> str:
    return "\n".join(
        [
            "Konsolidiere die geordneten Metadatenkandidaten von Teilen eines einzelnen Dokuments.",
            "Gib ausschließlich title, created und tags im vorgegebenen JSON-Schema zurück.",
            "Wähle einen dokumentweiten archivtauglichen Titel, ein fachliches Datum oder null, und nur passende Tags aus der erlaubten Liste.",
            _TITLE_LENGTH_RULE,
            f"Erlaubte Paperless-Tags: {vocabulary!r}",
        ]
    )
