from __future__ import annotations

from collections.abc import Callable

import pytest

from mistraldock.services.metadata import annotation_prompt, consolidation_prompt
from mistraldock.services.validation import TITLE_MAX_LENGTH, TITLE_MIN_LENGTH


@pytest.mark.parametrize("prompt", [annotation_prompt, consolidation_prompt])
def test_prompts_state_the_validated_title_length(prompt: Callable[[list[str]], str]) -> None:
    assert f"{TITLE_MIN_LENGTH} bis {TITLE_MAX_LENGTH} Zeichen" in prompt(["Telekommunikation"])
