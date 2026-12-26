import json
from pathlib import Path

BASE_URL = "https://parabank.parasoft.com/"
CREDENTIALS_FILE = Path(__file__).resolve().with_name(".parabank_credentials.json")


def load_credentials(path: Path = CREDENTIALS_FILE) -> dict[str, str]:
    try:
        credentials = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as error:
        raise RuntimeError(
            "Fresh ParaBank credentials are missing. Run "
            "'python scripts\\register_user.py' before the login tests."
        ) from error

    if not isinstance(credentials, dict) or not all(
        isinstance(credentials.get(key), str) and credentials[key]
        for key in ("username", "password")
    ):
        raise ValueError(f"Invalid ParaBank credentials file: {path}")

    return credentials