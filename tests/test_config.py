import json

import pytest

from config import load_credentials


def test_load_credentials_reads_generated_user(tmp_path):
    credentials_file = tmp_path / "credentials.json"
    credentials_file.write_text(
        json.dumps({"username": "fresh-user", "password": "test-password"}),
        encoding="utf-8",
    )

    assert load_credentials(credentials_file) == {
        "username": "fresh-user",
        "password": "test-password",
    }


def test_load_credentials_rejects_missing_password(tmp_path):
    credentials_file = tmp_path / "credentials.json"
    credentials_file.write_text(json.dumps({"username": "fresh-user"}), encoding="utf-8")

    with pytest.raises(ValueError, match="Invalid ParaBank credentials file"):
        load_credentials(credentials_file)
