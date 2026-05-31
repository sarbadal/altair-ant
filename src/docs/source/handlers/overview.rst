.. _handlers.overview:

Handler Overview
================

This page explains how handler selection works in AltairAnt and how to add a new handler safely.

What A Handler Is
-----------------

A handler is a class that decides whether it can process an input payload and, if yes, converts that payload into a pandas DataFrame.

Every handler implements the same contract from BaseSchemaHandler:

.. code-block:: python

    def can_handle(self, data: dict | list) -> bool: ...
    def to_dataframe(self, data: dict | list, **context) -> pd.DataFrame: ...
    def schema_name(self) -> str: ...
    def description(self) -> str: ...
    def example(self) -> dict | list: ...

See the base contract in src/altairant/df_loader/handlers/base_handler.py.

How Handler Selection Works
---------------------------

The loader uses first-match-wins behavior:

1. JsonToDataFrameLoader initializes and registers all handlers.
2. Input is normalized.
3. The loader iterates handlers in registration order.
4. The first handler whose can_handle returns True is selected.
5. to_dataframe is called for conversion.
6. If no handler matches, an explicit ValueError is raised.

Registration order is important because some shapes can overlap.

Registry Order And Why It Matters
---------------------------------

Current registration order is:

1. ColumnRowsHandler
2. ColumnarHandler
3. CSVHandler
4. ListOfDictsHandler
5. NestedDataKeyHandler

This order prevents broad handlers from capturing payloads intended for more specific handlers.
Example: NestedDataKeyHandler matches any dict containing a data key, so it must remain after CSVHandler (CSV payload can also include data).

Add A New Handler
-----------------

Step 1: Create the handler class

Add a new module under src/altairant/df_loader/handlers and subclass BaseSchemaHandler.

.. code-block:: python

    import pandas as pd
    from .base_handler import BaseSchemaHandler

    class MyNewSchemaHandler(BaseSchemaHandler):
        def can_handle(self, data: dict | list) -> bool:
            return (
                isinstance(data, dict)
                and data.get("type") == "my-new-schema"
                and "records" in data
            )

        def to_dataframe(self, data: dict, **context) -> pd.DataFrame:
            records = data["records"]
            # Optional context access if needed:
            # creds = context.get("credentials")
            return pd.DataFrame(records)

        def schema_name(self) -> str:
            return "My New Schema"

        def description(self) -> str:
            return "Converts my-new-schema payloads to DataFrame."

        def example(self) -> dict:
            return {
                "type": "my-new-schema",
                "records": [
                    {"id": 1, "name": "A"},
                    {"id": 2, "name": "B"}
                ]
            }

Step 2: Register it

In src/altairant/df_loader/handlers/registry.py:

- import your handler
- add BaseSchemaHandler.register(MyNewSchemaHandler()) in the correct position

Place specific handlers before broad handlers.

Step 3: Export it (optional but recommended)

In src/altairant/df_loader/handlers/__init__.py:

- import the class
- add it to __all__

Step 4: Add tests

Add tests that verify:

- can_handle returns True for valid input
- can_handle returns False for nearby but invalid input
- to_dataframe returns expected columns and row count
- loader selects your handler when multiple handlers are present

Design Guidelines For New Handlers
----------------------------------

- Keep can_handle narrow and deterministic.
- Do not mutate input payloads.
- Accept extra dependencies through context in to_dataframe.
- Raise clear errors only for truly invalid payloads for that handler.
- Return a DataFrame with stable column behavior.

Common Pitfalls
---------------

- Handler registered too late or too early, causing wrong selection.
- can_handle too generic, shadowing other handlers.
- Missing metadata methods (schema_name, description, example), which breaks inspection tools.
- Forgetting to register the new handler in registry.py.

Debugging Tips
--------------

- Initialize JsonToDataFrameLoader with verbose=True to see selected handler.
- Use inspector utilities to list available handlers and schema metadata.
- Review registry order whenever matching behavior is unexpected.