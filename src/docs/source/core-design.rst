.. _core-design:

Core Design
-----------

The package is organized into three main areas:

- ``df_loader``:
  Provides the JsonToDataFrameLoader and schema handlers that detect and transform input data into DataFrames.
- ``storage.gcs``:
  Provides GCSFileSystem, a context-manager based interface for opening GCS objects in text and binary modes.
- ``utils``:
  Provides shared helpers such as path_reader, which abstracts local file reads and gs:// reads behind one function.
