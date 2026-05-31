.. _handlers.columnar:

handlers.columnar_handler
=========================

ColumnarHandler
---------------

The ``ColumnarHandler`` processes data structured in the "columnar" schema, where data is represented as a dictionary mapping column names to lists of values. This format is common in data interchange and can be easily converted to a pandas DataFrame.

Class Reference
---------------

.. py:class:: ColumnarHandler

   A handler for processing data in the columnar format.

   Methods
   -------

   .. py:method:: can_handle(data)

      Checks if the input data conforms to the columnar schema.

      :param data: The input data to check.
      :type data: ``dict``
      :return: True if the data can be handled, False otherwise.

   .. py:method:: to_dataframe(data)

      Converts the input data into a pandas ``DataFrame``.

      :param data: The input data to convert.
      :type data: ``dict``
      :return: A pandas ``DataFrame`` constructed from the input data.

**Expected Input Format**

.. code-block:: json

    {
        "id": [1, 2, 3],
        "name": ["foo", "bar", "baz"],
        "value": [3.14, 2.71, 1.62]
    }

**How It Works**

- The handler checks if the input is a dictionary where all values are lists.
- It directly converts the dictionary into a pandas DataFrame, where keys become column names and values become column data.

**Schema Metadata**

- **Schema name:** Columnar Format
- **Description:** A format where data is represented as a dictionary of column names to lists of values.
- **Example:** See above.

**Usage Example**

.. code-block:: python

    from altairant.df_loader.handlers.columnar_handler import ColumnarHandler

    handler = ColumnarHandler()
    data = {
        "id": [1, 2, 3],
        "name": ["foo", "bar", "baz"],
        "value": [3.14, 2.71, 1.62]
    }
    if handler.can_handle(data):
        df = handler.to_dataframe(data)
        print(df)

**Notes**

- This schema is useful for data interchange where each column is represented as a list of values.
- The handler does not perform type inference or conversion; data is loaded as provided.