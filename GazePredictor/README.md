# GazePredictor

We have uploaded supermarket YOLO product detectors and SigLIP models for
grasp prompt–image alignment. [YOLO checkpoints](yolo/)

This directory contains the configuration, SKU labels, tokenizer and download
manifest for the 42-SKU SigLIP B/16-224 fine-tune. The full step-200 Big Vision
checkpoint includes model parameters and optimizer state. The dataset is the
TFDS 1.0.0 version used by the training run, with its original splits.

The 71-SKU run has its own TFDS data and step-362 checkpoint. [71-SKU bundle](71sku/)

| Split | Image–text pairs | Distinct JPEGs | Positive pairs | Negative pairs |
| --- | ---: | ---: | ---: | ---: |
| Train | 32,853 | 18,351 | 17,170 | 15,683 |
| Validation | 4,152 | 2,251 | 2,098 | 2,054 |
| Test | 3,922 | 2,132 | 1,984 | 1,938 |
| Total | 40,927 | 22,734 | 21,252 | 19,675 |

Each pair contains one JPEG crop and one grasp prompt. A crop can be paired
with multiple prompts. The distinct JPEG counts use SHA-256 of the encoded
image bytes. The dataset covers 42 SKUs and 84 hand-specific prompts, with
negative-only pairs for 24 right-hand prompts. Splits are grouped by source
episode.

## Download

Run from the repository root with Python 3.10 or later. Allow about 6 GiB for
the downloads and restored files.

```bash
python3 GazePredictor/download_assets.py
```

The script checks SHA-256 for every asset and restored file. Successful
downloads stay in the cache for retries. If you already downloaded the assets,
pass `--asset-dir /path/to/assets`.

- Checkpoint at `GazePredictor/checkpoint/checkpoint.bv-000000200/`
- Dataset at `GazePredictor/dataset/zerith_exhibition_comparison/1.0.0/`
- TFDS dataset splits available through
  `tfds.builder_from_directory("GazePredictor/dataset/zerith_exhibition_comparison/1.0.0")`
- Model and preprocessing settings in `GazePredictor/config.json`, with
  relative paths resolved from the repository root. Fine-tuning from the
  original WebLI initialization requires the upstream
  `webli_en_b16_224_63724782.npz` and the Big Vision trainer that consumes
  `pair_label`.

[Release assets](https://github.com/Curry-ZHR/Foveated_RuA/releases/tag/gazepredictor-42sku-v1)
