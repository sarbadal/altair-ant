"""This module defines a GCSFileSystem class that provides a simple interface for 
reading and writing files to Google Cloud Storage (GCS) using the 
Google Cloud Storage client library."""

import io
from contextlib import contextmanager
from dataclasses import dataclass
from typing import Callable, IO, Optional, Tuple
from google.cloud import storage
from google.auth.credentials import Credentials


@dataclass
class ModeHandler:
    """A helper dataclass to manage file mode handlers for GCSFileSystem."""
    create: Callable[[storage.Blob], IO]
    finalize: Callable[[storage.Blob, IO], None]


class GCSFileSystem:
    """A simple file system interface for Google Cloud Storage (GCS)."""

    def __init__(self, credentials: Credentials = None):
        """Initializes the GCSFileSystem with optional credentials."""
        self.client = storage.Client(credentials=credentials)
        self._mode_handlers = {
            "r": ModeHandler(
                create=lambda blob: io.StringIO(blob.download_as_bytes().decode("utf-8")),
                finalize=lambda blob, f: None,
            ),
            "rb": ModeHandler(
                create=lambda blob: io.BytesIO(blob.download_as_bytes()),
                finalize=lambda blob, f: None,
            ),
            "w": ModeHandler(
                create=lambda blob: io.StringIO(),
                finalize=lambda blob, f: blob.upload_from_string(f.getvalue()),
            ),
            "wb": ModeHandler(
                create=lambda blob: io.BytesIO(),
                finalize=self._finalize_write_binary,
            ),
        }

    def _finalize_write_binary(self, blob: storage.Blob, f: IO):
        f.seek(0)
        blob.upload_from_file(f)

    @contextmanager
    def open(self, path_or_bucket: str, blob_name: Optional[str] = None, mode: str = "r"):
        """Context manager for opening a file in GCS.

        Args:
            path_or_bucket (str): The name of the GCS bucket or a full gs:// path.
            blob_name (str): The name of the blob (file) in the bucket.
            mode (str): The mode to open the file ('r' for read, 'w' for write).

        Yields:
            A file-like object for reading or writing to the specified GCS blob.
        """
        bucket_name, resolved_blob_name = self._resolve_location(path_or_bucket, blob_name)
        bucket = self.client.bucket(bucket_name)
        blob = bucket.blob(resolved_blob_name)

        try:
            handler = self._mode_handlers[mode]
        except KeyError as exc:
            raise ValueError("Mode must be one of: r, rb, w, wb") from exc

        file_obj = handler.create(blob)
        try:
            yield file_obj
        finally:
            handler.finalize(blob, file_obj)
            file_obj.close()

    @staticmethod
    def _split_gcs_path(gcs_path: str) -> Tuple[str, str]:
        if not gcs_path.startswith("gs://"):
            raise ValueError("gcs_path must start with 'gs://'")
        path = gcs_path[5:]  # remove gs://

        # split once: bucket/object/path.txt
        parts = path.split("/", 1)
        if len(parts) != 2 or not parts[0] or not parts[1]:
            raise ValueError("gcs_path must be in the form gs://bucket-name/blob-name")

        return parts[0], parts[1]

    def _resolve_location(self, path_or_bucket: str, blob_name: Optional[str] = None) -> Tuple[str, str]:
        if blob_name is not None:
            if path_or_bucket.startswith("gs://"):
                raise ValueError("When blob_name is provided, first argument must be bucket name, not gs:// path")
            if not path_or_bucket or not blob_name:
                raise ValueError("Bucket name and blob name are required")
            return path_or_bucket, blob_name

        return self._split_gcs_path(path_or_bucket)
