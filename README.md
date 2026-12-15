# Quant ROCm – AMD Quantization & Acceleration

**Formerly Nunchaku (ROCm)** · ComfyUI on AMD Radeon and Instinct · Windows portable and Linux

Run 4-bit SVDQuant diffusion models inside ordinary ComfyUI graphs. Start with [FLUX.2 Klein 4B](example_workflows/flux.2-klein-4b.json) for a four-step image or [Qwen Edit 2511](example_workflows/qwen-edit-2511-single.json) to edit a photo. The loaders return a native `MODEL`. Keep using ComfyUI's CLIP, conditioning, VAE, sampler and scheduler. The optional [offline toolkit](https://github.com/TwelveNights/nunchaku-rocm/blob/main/docs/quant-rocm/calibration.md) creates portable INT4 files from local BF16 or FP16 weights.

![Reference, red hat edits, CPU vision edit, Canny and two-reference editing](assets/editing.jpg)

These are individual W7900 results. Compare the sign before and after editing. Text and identity can change, especially with a second reference.

**[Download Quant ROCm 2.0.0](https://github.com/TwelveNights/ComfyUI-nunchaku-rocm/releases/tag/v2.0.0)** · [Comfy Registry](https://registry.comfy.org/nodes/comfyui-nunchaku-rocm) The Registry ID stays `comfyui-nunchaku-rocm`, publisher `twelvenights`. The backend stays [nunchaku-rocm](https://github.com/TwelveNights/nunchaku-rocm) and imports as `nunchaku`. [Upgrade and recovery](docs/installation.md) · [Model guide](docs/models.md) · [Changes](CHANGELOG.md) · [Measurements](https://github.com/TwelveNights/nunchaku-rocm/blob/main/docs/quant-rocm/benchmarks.md)

## Install

1. Start from a working AMD ComfyUI. Verify that its Python sees the intended card and a nonempty HIP version. Use Manager's **Update** on **Nunchaku (ROCm)** or **Quant ROCm** when it offers 2.0.0. For manual installation, follow the [installation guide](docs/installation.md) with the matching wheel and `node.zip`. Search by the original Registry ID if needed. Install one copy.
2. On Windows portable use `python_embeded\python.exe -s` from the portable root. Manager's `install.py` checks for Triton, ROCm SDK headers and Python include/libs. For manual installs run that hook with the same interpreter. Restart ComfyUI and look for **Quant ROCm**.
3. Choose a template. Read the linked model terms and obtain the files you choose to use. Put the DiT in `models/diffusion_models`, encoders in `models/text_encoders` and VAE in `models/vae`. Existing paths and `extra_model_paths.yaml` continue to work. Refresh the model list and queue the graph.

No models ship with the pack. Quark, DeepCompressor, AITER, SageAttention and video pipelines are optional. The normal install uses the ROCm PyTorch already in ComfyUI.

## Choose a loader

| In the node search | Choose it for |
| --- | --- |
| Quant ROCm · Nunchaku DiT Loader (ROCm) | Standard Nunchaku INT4 FLUX.1, FLUX.2 Klein, Qwen-Image through 2512, Z-Image Turbo and SDXL. Saved ID `NunchakuRocmDiTLoader`. |
| Quant ROCm · Nunchaku LoRA Loader (ROCm) | Denoiser LoRAs for those adapters. Saved ID `NunchakuRocmLoraLoader`. |
| Quant ROCm · Calibrated INT4 Loader | Locally exported `quant_rocm_int4_v1`, tonera Qwen 2.1 and FLUX.3 Klein SVDQuant. Signed Kitchen tile files are experimental. |
| Quant ROCm · Inspect Model and GPU | Local file metadata, current free and reserved memory, device, dispatch counters and fallback reasons. Counters span the process. Run a sample first. |
| Quant ROCm · LTX-2.3 Lite | Experimental distilled 1.1 transformer with matching native AV connectors and video VAE. |
| ComfyUI Load Diffusion Model or Load Checkpoint | Native INT8 ConvRot, FP8, W4A8 and ordinary floating point examples. Support depends on ComfyUI and the installed kernels. |

Old workflows retain their IDs, widget order, defaults and links. The ten original UI files are unchanged. Use [the template directory](example_workflows/) for UI JSON and the [companion prompts](https://github.com/TwelveNights/nunchaku-rocm/tree/main/comfyui/workflows) for the HTTP API.

## Memory and speed

Start in ComfyUI's default memory mode. Repeating a seed may reuse the entire output. Change the seed when timing. The first sample includes file reads, model conversion and possible kernel builds.

* **8 GB trial** — try SDXL, Klein 4B or Z-Image Turbo, one image, CPU text encoding and tiled VAE decode. Test 1024² before adding controls.
* **12 GB trial** — Klein 4B or Z-Image Turbo, batch one. Enable CPU offload, start with one resident block and use tiled decode. Large references and encoders can dominate the peak.
* **16 GB** — the five original benchmark models ran at 1024² on an RX 7800 XT. Try default mode first. For Qwen 2.1 editing use the CPU encoder setting in the supplied graph.
* **Larger cards** — compare `--highvram` with default for repeated generations. Leave space for the encoder, VAE, reference tokens and ControlNet.

8 and 12 GB are tuning suggestions pending physical tests. The legacy loader's `auto` keeps the Qwen threshold below 20 GiB. FLUX and Z-Image also stream under low-memory modes or when the model plus a reserve exceeds device capacity. `enable` keeps the requested leading blocks plus two transfer buffers per streamed list. `disable` keeps all weights resident. SDXL and the calibrated loader load whole. Staging trades host RAM and transfer time for VRAM.

## LoRA and control

Place LoRAs in `models/loras`. Chain Nunchaku LoRA loaders after the Nunchaku DiT loader. The adapters append corrections to the low-rank branch and use hooks on ordinary layers. Zero strength disables that entry. Diffusers, PEFT, ComfyUI and Kohya mappings vary by family. Review unmatched key warnings. Handle text-encoder weights separately with native CLIP tools. DoRA, general LyCORIS, arbitrary attention replacements and packed-weight patching through the stock LoRA node are outside this path.

For editing and conditioning follow the [model guide](docs/models.md). The Qwen 2.1 and Z-Image Fun examples need a model patch. SDXL uses a ControlNet. FLUX.1 Fill, Canny and Depth each use their own DiT. Swapping these files can break conditioning.

## License

[Apache 2.0](LICENSE). See [NOTICE](NOTICE) and [model sources](docs/models.md) for credit and individual terms. This project is an independent AMD adaptation of [Nunchaku](https://github.com/nunchaku-ai/nunchaku) and [SVDQuant](https://arxiv.org/abs/2411.05007).
