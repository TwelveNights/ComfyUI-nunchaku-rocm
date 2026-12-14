# Changes

## 2.0.0 · local candidate · 2026-12-15

Quant ROCm – AMD Quantization & Acceleration, formerly Nunchaku (ROCm). Update the existing `comfyui-nunchaku-rocm` installation with the matching `nunchaku-rocm` 2.x backend. [Installation and rollback](docs/installation.md) cover Linux and Windows portable.

* Preserved both Nunchaku node IDs, widget order and defaults, native MODEL links, directories, publisher and ten original UI workflows. Added 44 templates and a pinned file catalog with offline verification.
* Added calibrated INT4, model and device diagnostics, and experimental LTX-2.3 Lite nodes. Fixed lazy Linear assignment on Windows portable. Added Qwen 2511 multi-reference timesteps and masks, FLUX.2 Klein KV caching, SDXL and Z-Image controls.
* Added bounded FLUX and Z-Image staging, cancellation checks and LoRA invalidation. Existing `cpu_offload` and block count controls remain available.
* Added model-specific Qwen Edit examples, scaled FP8 T5 and offline SDXL fine-tune recipes. Portable Windows headers are scoped to Triton initialization.
* See [model limits](docs/models.md) before selecting optional workflows. Staging can reduce peak allocations at the cost of speed. Qwen 2.1 editing defaults to CPU vision.

## 1.3.3

Previous Manager version paired with nunchaku-rocm 1.3.0. Keep a backup of both for rollback.
