# Shelf Bottle Counter

Yunze Wu | ITAI 1378 | Tier 1

An inventory worker needs to see where a count went wrong. This prototype uses a pretrained detector so the project can focus on counting and auditing detections on a CPU. Each retained bottle box contributes one to the count and can be checked on the annotated photograph.

## Run and evaluate

Open the [executed Colab notebook](https://colab.research.google.com/drive/1n4hu_1aOQORXG4pax1O_S3JL8crNpV0M). The model is TorchVision SSDLite320 MobileNetV3 with COCO weights. The evaluation uses the bottle label and a score threshold of 0.50. See [data and labels](data/README.md) and the [per-image results](results/counts.csv).

## Blueprint and results

Start with a few photographs to verify the complete detection pipeline, connect annotated data, then fix the threshold and measure the errors. Package the code and results after inspecting failed predictions. The proposal targets for a future evaluation are at least 75% exact counts and mean absolute error at most 0.50 bottles per image. These targets were documented retrospectively.

On 24 images the detector counted 24 bottles against 25 reference bottles. Nine images had exactly correct counts (37.5%), and mean absolute error was 0.79. The always-one baseline was correct on 23 images because 23 had one labeled bottle. Similar totals can conceal errors at individual shelf positions.

If the primary source becomes unavailable, use the pinned BeerBB-1K revision. To test whether the detector works on real shelves, evaluate empty and multi-bottle scenes separately. Free Colab CPU is the planned runtime.

[Proposal](docs/MD_Wu_Yunze_ITAI1378.pdf) · [Final slides](docs/presentation.pdf) · [Tool usage](docs/AI_usage_log.md)

The [portable notebook](notebooks/ShelfBottleCounter.ipynb) uses a pinned dataset revision. Install the packages in requirements.txt, start Jupyter, and run the cells in order. The archived CSV comes from the original Colab evaluation.
