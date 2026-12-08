# GazePredictor YOLO checkpoints

| SKU coverage | Camera and task | Checkpoint |
| --- | --- | --- |
| 42 active SKUs | Wrist, general detection | [`wrist_general_42sku_20261028_best.pt`](https://github.com/Curry-ZHR/Foveated_RuA/releases/download/gazepredictor-yolo-v1/wrist_general_42sku_20261028_best.pt) |
| 42 active SKUs | Wrist, grasped object | [`wrist_held_object_42sku_20261029_best.pt`](https://github.com/Curry-ZHR/Foveated_RuA/releases/download/gazepredictor-yolo-v1/wrist_held_object_42sku_20261029_best.pt) |
| 71 SKUs | Wrist | [`wrist71_candidate_h_20261020_best.pt`](https://github.com/Curry-ZHR/Foveated_RuA/releases/download/gazepredictor-yolo-v1/wrist71_candidate_h_20261020_best.pt) |
| 71 SKUs | Head | `best71_v42.pt` inside `yolo71-v42.tar.gz` ([v0.1.1 draft](https://github.com/Curry-ZHR/Foveated_RuA/releases/tag/untagged-3953c4ad90e7fee5696f), requires repository write access) |

The 42-SKU exhibition crop pipeline used `best71_v42.pt` for wrist and head
images. Use its class table and postprocessing settings to reproduce its
detector outputs. [Head detector configuration](../../Reverse/checkpoints/yolo/delivery_best71_v42/)

The two 42-SKU wrist checkpoints were delivered for general wrist detections
and grasped-object recognition, respectively. Both use 42 active classes in
the original 71-ID class mapping.

The three standalone downloads can be checked with [SHA256SUMS](SHA256SUMS).
The head weight hash is recorded in the [head detector metrics](../../Reverse/checkpoints/yolo/delivery_best71_v42/metrics.json).
