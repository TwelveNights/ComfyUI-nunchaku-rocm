# Models and workflows

Open a [UI template](../example_workflows/) and keep the loader, encoder type, VAE and sampling settings together. The [source catalog](sources.json) lists the 70 public files referenced by these graphs with destination filenames, repository, revision, remote path, byte count, SHA-256 and model-card license. The card snapshot was checked on 14 and 15 December 2026. A listed file can still require acceptance of upstream terms. Some community cards say only `other`. Check the base model and derivative licenses before use. No files download on import.

```sh
python preflight.py --comfy /path/to/ComfyUI --template qwen-edit-2511-single --verify
```

Use the printed links for missing models. For a browser download rename `diffusion_pytorch_model.fp16.safetensors` to `sdxl-canny.fp16.safetensors` and the LTX Lite transformer's `diffusion_pytorch_model.safetensors` to `ltx23-lite.safetensors`. Templates ending in `-amd`, including [klein-amd](../example_workflows/klein-amd.json), expect a private [local export](https://github.com/TwelveNights/nunchaku-rocm/blob/main/docs/quant-rocm/calibration.md). The inspector can identify metadata without loading a model onto the GPU.

## Getting an image

The following routes produced images on at least one AMD system. The original Klein 4B, Schnell, Z-Image Turbo, Qwen Lightning and SDXL templates also ran on Windows. See the [hardware matrix](https://github.com/TwelveNights/nunchaku-rocm/blob/main/docs/quant-rocm/status.md) for limits.

| Template | Files and settings |
| --- | --- |
| [Klein 4B](../example_workflows/flux.2-klein-4b.json), [edit](../example_workflows/flux.2-klein-4b-edit.json), [LoRA](../example_workflows/flux.2-klein-4b-lora.json) | [tonera INT4](https://huggingface.co/tonera/FLUX.2-klein-4B-Nunchaku), Qwen3 4B and FLUX.2 VAE. Use four steps. The [Old Gods](https://huggingface.co/Norod78/flux2-klein-4b-lora-old-gods) graph uses model weights only. |
| [Klein 9B](../example_workflows/flux.2-klein-9b.json), [9B KV](../example_workflows/flux.2-klein-9b-kv.json) | Qwen3 8B FP8 mixed. The [KV checkpoint](https://huggingface.co/tonera/FLUX.2-klein-9b-kv-Nunchaku) needs the native cache patch and a reference latent. Respect [9B terms](https://huggingface.co/black-forest-labs/FLUX.2-klein-9B). |
| [FLUX.3 Klein](../example_workflows/flux3-klein.json), [edit](../example_workflows/flux3-klein-edit.json) | Calibrated loader with [tonera INT4](https://huggingface.co/tonera/flux-3-image-klein-nunchaku), Qwen3-VL 4B INT8 ConvRot and FLUX.2 VAE. Check [BFL terms](https://huggingface.co/black-forest-labs/flux-3-image-klein-comfy). |
| FLUX.1 [Schnell](../example_workflows/flux.1-schnell.json), [Dev](../example_workflows/flux.1-dev.json), [Krea](../example_workflows/flux.1-krea-dev.json), [Kontext](../example_workflows/flux.1-kontext-dev.json) | [Nunchaku INT4](https://huggingface.co/nunchaku-ai), CLIP-L, T5-XXL and ae.safetensors. Dev derivatives have non-commercial terms. Kontext takes a reference. [Schnell with scaled FP8 T5](../example_workflows/flux.1-schnell-fp8-t5.json) changes only the T5 encoder and ran on Windows. |
| [Qwen-Image](../example_workflows/qwen-image.json), [Lightning](../example_workflows/qwen-image-lightning.json), [2512](../example_workflows/qwen-image-2512.json), [2512 Lightning](../example_workflows/qwen-image-2512-lightning.json) | Qwen2.5-VL 7B FP8 scaled and Qwen Image VAE. Original Lightning has the speed weights baked in. Use the separate matching lightx2v LoRA for [QuantFunc 2512](https://huggingface.co/QuantFunc/Nunchaku-Qwen-Image-2512). |
| [Original Edit Lightning](../example_workflows/qwen-edit-lightning.json), [Edit 2509](../example_workflows/qwen-edit-2509.json) | Keep Qwen2.5-VL FP8 and the original Qwen Image VAE. Original Edit uses a single image and a four-step checkpoint. Edit 2509 uses the Plus encoder with `index` reference positioning. |
| [Qwen Edit 2511 single](../example_workflows/qwen-edit-2511-single.json), [two references](../example_workflows/qwen-edit-2511-two-references.json), [two with Lightning](../example_workflows/qwen-edit-2511-lightning.json) | Use [QuantFunc balance INT4](https://huggingface.co/QuantFunc/Nunchaku-Qwen-Image-EDIT-2511). Reference tokens get timestep zero. The four-step graphs use [lightx2v](https://huggingface.co/lightx2v/Qwen-Image-Edit-2511-Lightning). Mixed W8A16 files need another loader. |
| Qwen 2.1 [standard](../example_workflows/qwen-21.json), [standard edit](../example_workflows/qwen-21-edit.json), [Turbo](../example_workflows/qwen-21-turbo.json), [Turbo edit](../example_workflows/qwen-21-turbo-edit.json), [INT8](../example_workflows/qwen-21-turbo-int8.json) | [Tonera W4A4](https://huggingface.co/tonera/Qwen-Image-2.1-Turbo-Nunchaku) or native [Comfy-Org INT8 ConvRot](https://huggingface.co/Comfy-Org/Qwen-Image-2.1). Use Qwen3-VL 8B INT8 and the **2.1 VAE**. Keep vision encoding on CPU for editing. A GPU vision run crashed on the W7900. Check the Qwen Research license. |
| [Krea 2 Raw](../example_workflows/krea2-raw.json), [Krea 2 Turbo](../example_workflows/krea2-turbo.json), [style reference](../example_workflows/krea2-style.json) | [Krea 2](https://huggingface.co/Comfy-Org/Krea-2) native INT8 ConvRot and Qwen3-VL 4B. Use the style model patch for references. Krea 2 Community License. |
| [Z-Image Turbo](../example_workflows/z-image-turbo.json), [Base](../example_workflows/z-image-base-int8.json) | Nunchaku INT4 Turbo or [native INT8 Base](https://huggingface.co/Comfy-Org/Z-Image). Use Qwen3 4B. Omni inputs are unsupported by the Turbo adapter. |
| [SDXL](../example_workflows/sdxl.json), [Turbo](../example_workflows/sdxl-turbo.json), [WAI Illustrious](../example_workflows/sdxl-illustrious.json), [Noob](../example_workflows/sdxl-noob.json) | INT4 UNet plus CLIP-L, CLIP-G and SDXL VAE. Start at 512² for Turbo. Check OpenRAIL and derivative terms, including [Turbo](https://huggingface.co/stabilityai/sdxl-turbo). |
| [Chroma1-HD FP8](../example_workflows/chroma-hd-fp8.json) | Native [Chroma1-HD](https://huggingface.co/Comfy-Org/Chroma1-HD), T5-XXL and ae.safetensors. Use the beta scheduler. |
| [Anima](../example_workflows/anima-base.json), [Turbo INT8](../example_workflows/anima-turbo-int8.json), [SD3.5 Large FP8](../example_workflows/sd35-large-fp8.json) | Native loaders. The [Anima](https://huggingface.co/circlestone-labs/Anima) pair uses Qwen3 0.6B and non-commercial terms. SD3.5 uses a [complete checkpoint](https://huggingface.co/Comfy-Org/stable-diffusion-3.5-fp8) under Stability AI Community terms. |

### Calibrate an SDXL fine-tune

The [RealVisXL Lightning](../example_workflows/sdxl-realvisxl-lightning-amd.json), [Juggernaut XL](../example_workflows/sdxl-juggernaut-xl-amd.json) and [Animagine XL](../example_workflows/sdxl-animagine-xl-amd.json) templates load **local INT4 exports**. Follow the [SDXL recipe](https://github.com/TwelveNights/nunchaku-rocm/blob/main/docs/quant-rocm/calibration.md#export-a-full-sdxl-fine-tune) with the original full FP16 checkpoint and matching sampling settings. The templates use external CLIP-L, CLIP-G and SDXL VAE files. Preserve the original model terms and attributions. [RealVisXL V5.0 Lightning](https://huggingface.co/SG161222/RealVisXL_V5.0_Lightning) and [Animagine XL 3.1](https://huggingface.co/cagliostrolab/animagine-xl-3.1) list OpenRAIL++. [Juggernaut XL v9](https://huggingface.co/RunDiffusion/Juggernaut-XL-v9) lists CreativeML Open RAIL-M and additional service terms.

### Other formats

Legacy group-16 NVFP4 files with explicit E2M1 metadata go through floating-point emulation on the original loader. This compatibility path is unverified for image quality in 2.0. It never selects the native INT4 instruction. For fastest operation on Radeon start with the signed INT4 graph for the model.

## Supply your own inputs

Select your photos in Load Image. Graphs refer to `reference.png`, `example.png` or `style.png` under ComfyUI's input directory. For Qwen Edit describe what should change and what should remain. Use distinct references in the two slots. Additional references increase token count and can change the subject's identity or lettering. Start with a single image.

* [FLUX.1 Fill](../example_workflows/flux.1-fill.json) reads the mask from a transparent area in `masked.png`. Use an RGBA image with the same canvas size as the desired output. You can paint a mask in ComfyUI. For outpainting, extend the canvas with transparent pixels. A 1024² image expanded to 1280 × 1024 on the RX 7800 XT.
* [FLUX.1 Canny](../example_workflows/flux.1-canny.json) extracts edges. [Depth](../example_workflows/flux.1-depth.json) expects a prepared grayscale depth map in `depth.png`. Each uses a dedicated Dev checkpoint.
* [SDXL Canny](../example_workflows/sdxl-canny.json) uses a separate model under `models/controlnet`. [Z-Image Fun](../example_workflows/z-image-turbo-canny.json) and [Qwen 2.1 Union](../example_workflows/qwen-21-turbo-canny.json) use `models/model_patches`. Try the same seed with control enabled and strength zero. For pose input, feed a prepared pose map directly to the Union node in place of Canny. See the [control tests](https://github.com/TwelveNights/nunchaku-rocm/blob/main/comfyui/README.md#check-encoders-and-controls). Other Union modes and arbitrary attention patches remain unverified.

## Large models and experimental templates

[MiniMax-H3 W4A8](../example_workflows/minimax-h3-w4a8.json) and [MiniMax-H3 INT8](../example_workflows/minimax-h3-int8.json) use the pruned image transformers, Qwen3-VL 32B, the MiniMax VAE and a six-step distilled schedule. Both rendered at 2048² on a W7900. Budget for the encoder and activations as well as the DiT. See the [MiniMax terms](https://huggingface.co/Comfy-Org/MiniMax-H3-Image).

[P-Image](../example_workflows/p-image-int8.json) uses native ComfyUI PH3 conditioning. Only the graph has been verified. Review the [community terms](https://huggingface.co/PrunaAI/P-Image-OSS-Comfy).

[LTX-2.3 Lite](../example_workflows/ltx23-lite.json) requires both the separate distilled 1.1 Lite transformer and the matching [Lightricks checkpoint](https://huggingface.co/Lightricks/LTX-2.3) for connectors and decoders. Keep that checkpoint in `models/checkpoints`. [Wan 2.2](../example_workflows/wan22-two-experts.json) pairs high and low noise experts with the corresponding LoRAs. These are optional video graphs. Validate short clips first. No temporal or audio quality guarantee.
