.. _handlers.column-rows:

handlers.column_rows_handler
============================

ColumnRowsHandler
-----------------

The ``ColumnRowsHandler`` processes JSON data structured in the "column-rows" schema, where data is represented as a dictionary with two keys:

- ``columns``: a list of dictionaries, each specifying a column's name and (optionally) its data type.
- ``rows``: a list of lists, where each inner list represents a row of values.

This handler converts such data into a pandas DataFrame, applying the specified data types where possible.

Class Reference
---------------

.. py:class:: ColumnRowsHandler

   A handler for processing data in the column-rows format.

   Methods
   -------

   .. py:method:: can_handle(data)

      Checks if the input data conforms to the column-rows schema.

      :param data: The input data to check.
      :type data: ``dict``
      :return: True if the data can be handled, False otherwise.

   .. py:method:: to_dataframe(data)

      Converts the input data into a pandas ``DataFrame``, applying specified data types.

      :param data: The input data to convert.
      :type data: ``dict``
      :return: A pandas ``DataFrame`` constructed from the input data.

**Expected Input Format**

.. code-block:: json

    {
        "columns": [
            {"name": "id", "dtype": "int64"},
            {"name": "name", "dtype": "string"},
            {"name": "value", "dtype": "float64"}
        ],
        "rows": [
            [1, "foo", 3.14],
            [2, "bar", 2.71]
        ]
    }

**How It Works**

- The handler checks for the presence of both ``columns`` and ``rows`` keys.
- It extracts column names and uses them as DataFrame headers.
- If a ``dtype`` is specified for a column, it attempts to cast the column to the corresponding pandas type:
  
  - ``int64`` → ``Int64``
  - ``float64`` → ``float64``
  - ``string`` → ``string``
  - ``bool`` → ``boolean``

- If type conversion fails for a column, the handler leaves the data as-is (fails silently).

**Schema Metadata**

- **Schema name:** Column-Rows Format
- **Description:** A format where data is represented as a dictionary with 'columns' metadata and 'rows' data.
- **Example:** See above.

**Usage Example**

.. code-block:: python

    from altairant.df_loader.handlers.column_rows_handler import ColumnRowsHandler

    handler = ColumnRowsHandler()
    data = {
        "columns": [
            {"name": "id", "dtype": "int64"},
            {"name": "name", "dtype": "string"},
            {"name": "value", "dtype": "float64"}
        ],
        "rows": [
            [1, "foo", 3.14],
            [2, "bar", 2.71]
        ]
    }
    if handler.can_handle(data):
        df = handler.to_dataframe(data)
        print(df)

**Notes**

- The handler is robust to missing or incorrect dtype specifications; columns will remain uncast if conversion fails.
- This schema is useful for data interchange where column metadata and row data are separated, and explicit typing is desired.
