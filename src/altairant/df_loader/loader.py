"""This module defines the JsonToDataFrameLoader class, which is responsible for 
loading JSON data into a DataFrame using registered schema handlers."""
import json
import pandas as pd
from .handlers.base_handler import BaseSchemaHandler
from .handlers.registry import register_all_handlers
from ..utils.path_reader import read_path
 
 
class JsonToDataFrameLoader:
    def __init__(self, verbose: bool = False, **context):
        """Accepts optional gcs_reader dependency"""
        self.context = context or {}
        self.verbose = verbose
        register_all_handlers()
        self.handlers = BaseSchemaHandler.get_all_handlers()

        if self.verbose:
            print("Registered handlers:")
            for h in self.handlers:
                print("-", h.__class__.__name__)

    def _normalize_input(self, data: str | dict) -> dict:
        if isinstance(data, str):
            return json.loads(data)
        if isinstance(data, (dict, list)):
            return data
        raise ValueError("Input must be a JSON string or a dictionary.")
 
    def load(self, data: str | dict, verbose: bool = False) -> pd.DataFrame:
        verbose = verbose or self.verbose
        data = self._normalize_input(data)

        for handler in self.handlers:
            if handler.can_handle(data):
                if verbose:
                    print(f"Using handler: {handler.__class__.__name__}")
                return handler.to_dataframe(data, **self.context)
 
        raise ValueError("No suitable schema handler found.")

    def load_from_path(self, path: str, credentials=None, verbose: bool = False) -> pd.DataFrame:
        verbose = verbose or self.verbose
        self.context["credentials"] = credentials
        if verbose:
            print(f"Reading data from path: {path}")
        content = read_path(path, credentials=credentials)
        return self.load(content, verbose=verbose)