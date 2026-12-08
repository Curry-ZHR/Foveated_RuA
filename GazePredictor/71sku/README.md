# GazePredictor 71-SKU

This bundle contains the selected SigLIP B/16-224 step-362 checkpoint and the
original TFDS 1.0.0 dataset from the 400-step training run. Step 362 had the
lowest recorded training loss. The checkpoint includes model parameters and
optimizer state.

The training crop pipeline used separate head and wrist YOLO weights. [YOLO checkpoints](../yolo/)

| Split | Image–text pairs | Distinct JPEGs | Positive pairs | Negative pairs |
| --- | ---: | ---: | ---: | ---: |
| Train | 109,794 | 53,819 | 53,819 | 55,975 |
| Validation | 14,102 | 6,929 | 6,929 | 7,173 |
| Test | 15,500 | 7,648 | 7,648 | 7,852 |
| Total | 139,396 | 68,396 | 68,396 | 71,000 |

Each record contains one JPEG crop, a grasp prompt and a binary pair label.
The distinct JPEG counts use SHA-256 of the encoded image bytes. The dataset
contains 71 SKUs and 142 hand-specific prompts. Splits are grouped by source
episode.

## Download

Run from the repository root with Python 3.10 or later. Allow about 9 GiB for
the downloads and restored files.

```bash
python3 GazePredictor/download_assets.py --bundle 71sku
```

The script checks SHA-256 for every archive, data shard and restored file.
Successful downloads stay in the cache for retries. Use `--asset-dir` when the
Release assets are already available locally.

- Checkpoint at `GazePredictor/71sku/checkpoint/checkpoint.bv-000000362/`
- Dataset at `GazePredictor/71sku/dataset/zerith71_comparison/1.0.0/`
- TFDS splits available through
  `tfds.builder_from_directory("GazePredictor/71sku/dataset/zerith71_comparison/1.0.0")`
- Training settings in `GazePredictor/71sku/config.json`, with paths resolved
  from the repository root. Training from the original initialization requires
  the upstream `webli_en_b16_224_63724782.npz` and the Big Vision trainer that
  consumes `pair_label` and supports gradient accumulation.

[Release assets](https://github.com/Curry-ZHR/Foveated_RuA/releases/tag/gazepredictor-71sku-v1)
