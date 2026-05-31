.. _data-flow:

High-Level Data Flow
--------------------

A typical DataFrame loading flow is:

- Create JsonToDataFrameLoader.
- Normalize input (JSON string, dictionary, or list).
- Iterate through registered handlers in priority order.
- Select the first handler whose can_handle method returns True.
- Convert payload to a pandas DataFrame via to_dataframe.
- Raise an explicit error if no handler matches.

When loading by path, the loader uses path_reader to read either:

- Local files via standard file open.
- GCS paths via GCSFileSystem and provided credentials.