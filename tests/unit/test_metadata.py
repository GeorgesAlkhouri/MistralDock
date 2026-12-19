from __future__ import annotations

import jsonschema
import pytest

from mistraldock.services.metadata import metadata_response_format
from mistraldock.services.validation import TITLE_MAX_LENGTH, TITLE_MIN_LENGTH


def _validate_response(title: str) -> None:
    schema = metadata_response_format(["Telekommunikation"])["json_schema"]["schema"]
    jsonschema.validate({"title": title, "created": None, "tags": []}, schema)


@pytest.mark.parametrize("length", [TITLE_MIN_LENGTH, TITLE_MAX_LENGTH])
def test_response_schema_accepts_titles_the_validator_accepts(length: int) -> None:
    _validate_response("x" * length)


@pytest.mark.parametrize("length", [TITLE_MIN_LENGTH - 1, TITLE_MAX_LENGTH + 1])
def test_response_schema_rejects_titles_the_validator_rejects(length: int) -> None:
    with pytest.raises(jsonschema.ValidationError, match="title"):
        _validate_response("x" * length)
