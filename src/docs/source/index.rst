.. _home:

altair-ant documentation
========================

AltairAnt is a Python library that streamlines data ingestion and cloud storage 
access for analytics and ETL workflows. It provides:

- Automatic conversion of diverse JSON and CSV data formats into pandas DataFrames using a flexible, handler-based loader.
- Seamless reading and writing of files on both local storage and Google Cloud Storage (GCS) with a simple, file-like API.

AltairAnt is ideal for teams handling varied data sources, enabling fast normalization and analysis 
with minimal boilerplate. Its modular design makes it easy to extend for new data formats or storage backends.

Core Design
-----------

:doc:`core-design` provides an in-depth look at the package's architecture, data flow, 
supported schemas, extensibility model, storage layer, public API, use cases, and design tradeoffs.

.. toctree::
   :maxdepth: 2
   :caption: Core Design
   :hidden:

   core-design

High-Level Data Flow
--------------------

:doc:`data-flow` describes the step-by-step process of how AltairAnt ingests data,
from initial loading to final DataFrame output, including handler selection and storage access.

.. toctree::
   :maxdepth: 2
   :caption: Data Flow
   :hidden:

   data-flow

Handler Registry
----------------

:doc:`handlers/overview` The package includes a registry of handlers for various JSON and CSV schemas, such as 
``column-rows`` and ``row-column`` formats. Each handler implements a common interface 
for schema detection and DataFrame conversion.

.. toctree::
   :maxdepth: 2
   :caption: Handlers
   :hidden:

   handlers/overview
   handlers/column-rows
   handlers/columnar

Extensibility Model
-------------------

Schema handling is based on an abstract base class with required methods:

- ``can_handle``
- ``to_dataframe``
- ``schema_name``
- ``description``
- ``example``

Handlers are registered centrally, and the registry is reset and rebuilt during loader 
initialization. This makes behavior deterministic and test-friendly, and gives a 
clear extension point for custom schema support.

Storage Layer Overview
----------------------

GCSFileSystem provides an open method with support for:

- ``r`` and ``rb`` for reading text or bytes from GCS objects.
- ``w`` and ``wb`` for writing text or bytes to GCS objects.
- ``gs://bucket/blob`` style paths or explicit bucket plus blob arguments.

The API mirrors local file usage patterns, reducing cognitive overhead when moving from local to cloud-backed files.

Public Import Surface
---------------------

Current top-level package export exposes GCSFileSystem directly. DataFrame loading utilities are imported from the df_loader package.

Practical Use Cases
-------------------

AltairAnt is well suited for:

- Ingesting inconsistent API responses into a uniform DataFrame workflow.
- Building ETL utilities that accept both local and cloud-stored inputs.
- Prototyping schema evolution where new payload shapes appear over time.
- Reducing repetitive glue code around CSV, JSON variants, and GCS access.

Design Tradeoffs
----------------

- First-match handler selection is simple and fast, but handler ordering matters.
- Some dtype conversions in column-rows mode fail gracefully rather than strictly, favoring robustness over hard validation.
- Local and GCS path reads are unified, but credential handling remains an explicit caller responsibility for cloud paths.

Summary
-------

AltairAnt provides a clean separation between schema detection, DataFrame conversion, and storage access. 
Its handler registry pattern makes ingestion logic easy to extend, while its GCS file-system abstraction 
keeps cloud file operations close to familiar local file semantics.


