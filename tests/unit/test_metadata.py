from __future__ import annotations

from collections.abc import Callable

import pytest

from mistraldock.services.metadata import (
    annotation_prompt,
    consolidation_prompt,
    metadata_response_format,
)
from mistraldock.services.validation import TITLE_MAX_LENGTH, TITLE_MIN_LENGTH


def test_response_schema_limits_title_to_the_validated_length() -> None:
    response_format = metadata_response_format(["Telekommunikation"])
    schema = response_format["json_schema"]["schema"]

    assert schema["properties"]["title"]["minLength"] == TITLE_MIN_LENGTH
    assert schema["properties"]["title"]["maxLength"] == TITLE_MAX_LENGTH
    assert "title" in schema["required"]


@pytest.mark.parametrize("prompt", [annotation_prompt, consolidation_prompt])
def test_prompts_state_the_validated_title_length(prompt: Callable[[list[str]], str]) -> None:
    assert f"{TITLE_MIN_LENGTH} to {TITLE_MAX_LENGTH} characters" in prompt(["Telekommunikation"])


@pytest.mark.parametrize("prompt", [annotation_prompt, consolidation_prompt])
def test_prompts_keep_the_title_in_the_document_language(
    prompt: Callable[[list[str]], str],
) -> None:
    assert "language of the document; do not translate" in prompt(["Telekommunikation"])
