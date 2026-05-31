"""
ReadCSV handler for loading CSV data into a DataFrame.
Supports:
- raw CSV string
- local file path
- GCS path (gs://...)
"""
import io
from pathlib import Path
from typing import Any, Dict

import pandas as pd
from google.auth.credentials import Credentials
from google.oauth2 import service_account

from .base_handler import BaseSchemaHandler
from altairant.utils.path_reader import read_path


class ReadCSV(BaseSchemaHandler):
    def __init__(
        self,
        read_csv_kwargs: Dict[str, Any] | None = None,
        default_credentials: Credentials | None = None,
    ):
        super().__init__()
        self.read_csv_kwargs = read_csv_kwargs or {}
        self.default_credentials = default_credentials

    def schema_name(self) -> str:
        return "read_csv"

    def description(self) -> str:
        return (
            "Handles CSV input from raw string data or from a path. "
            "Supports local files and GCS paths (gs://)."
        )

    def example(self) -> Dict[str, Any]:
        return "Not available yet"

    def can_handle(self, data: Any) -> bool:
        # direct string source (raw CSV text or path), or object payload
        return (
            isinstance(data, str)
            or (
                isinstance(data, dict)
                and data.get("type") in {"read_csv", "csv"}
                and ("data" in data or "path" in data)
            )
        )

    def to_dataframe(self, data_or_csv_file_path: str, **context) -> pd.DataFrame:
        delimiter = context.get("delimiter", ",")
        read_kwargs = {**self.read_csv_kwargs, **context.get("read_csv_kwargs", {})}
        credentials = self._resolve_credentials(context)

        csv_content = self._normalize_data_or_path(
            data_or_csv_file_path, 
            credentials=credentials
        )
        return pd.read_csv(io.StringIO(csv_content), sep=delimiter, **read_kwargs)

    def _normalize_data_or_path(self, data_or_csv_file_path: str, **context) -> str:
        if self._looks_like_path(data_or_csv_file_path):
            return read_path(data_or_csv_file_path, **context)
        return data_or_csv_file_path

    def _resolve_credentials(self, context: Dict[str, Any]) -> Credentials | None:
        # API option 1: pass credentials object directly
        if context.get("credentials") is not None:
            return context["credentials"]

        # API option 2: pass service account file path
        credentials_path = context.get("credentials_path")
        if credentials_path:
            return service_account.Credentials.from_service_account_file(credentials_path)

        return self.default_credentials

    @staticmethod
    def _looks_like_path(value: str) -> bool:
        if value.startswith("gs://"):
            return True
        p = Path(value).expanduser()
        if p.exists():
            return True

        # probable CSV text
        if "\n" in value or "\r" in value:
            return False

        # heuristic: looks like filename/path, not comma-delimited row text
        return p.suffix.lower() in {".csv", ".txt", ".tsv"} and "," not in value