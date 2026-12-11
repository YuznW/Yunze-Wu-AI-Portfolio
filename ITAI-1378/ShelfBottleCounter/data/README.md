# Evaluation data

Use the paired JPEG photographs and JSON bounding-box annotations from [BeerBB-1K at the evaluation revision](https://github.com/devfoo-one/BeerBB-1K/tree/b105166f6d80db18dbe6733ee1aa38150be8e87b/BeerBB-1K). Each row in [counts.csv](../results/counts.csv) identifies a photograph. Preserve leading zeros when resolving filenames. Count the annotated bottles per image and compare with the number of retained detections. This subset is heavily weighted toward single-bottle images.
