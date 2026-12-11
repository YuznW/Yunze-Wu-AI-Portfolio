# AfterCare | Nurse review prototype

ITAI 2277 · Yunze Wu

This course prototype preserves a draft note and a reviewer's decision in SQLite. The included example replays a recorded dialogue excerpt. It does not require a model download. The reviewer can approve an edited note or reject it with a reason. The original draft remains available for comparison.

## Run the demonstration

Open AfterCare_Project_Delivery.ipynb in Google Colab and run the cells in order. For local use, install Jupyter and ipywidgets in a Python environment and open the notebook there. Use an empty working directory for a fresh SQLite database. The second code cell checks that an independent database connection can retrieve the edit and that a duplicate decision is rejected. The last cell provides the interactive review form.

The recorded example demonstrates the review workflow. Live model generation requires a separately configured adapter and weights. Use only demonstration data.
