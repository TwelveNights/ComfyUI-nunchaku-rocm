# Installation and recovery

Use an AMD build of PyTorch and matching torchvision before installing. Use the **same interpreter** that starts ComfyUI. Python 3.12 was used for validation. Run this check from a terminal in that environment.

```sh
python -c "import torch, torchvision, triton; print(torch.__version__, torch.version.hip, triton.__version__); print(torch.cuda.get_device_properties(0))"
```

PyTorch exposes ROCm through the `torch.cuda` API. Select the discrete GPU in a multi-adapter installation. If the check fails, follow [AMD's PyTorch instructions](https://rocm.docs.amd.com/projects/install-on-linux/en/latest/install/3rd-party/pytorch-install.html) or use a matching AMD portable distribution. Avoid a second package named `nunchaku` in this environment. Both distributions own the same import path.

## Manager and in-place upgrade

The existing listing and folder survive the name change. When Manager offers 2.0.0, update the existing listing, let Manager install requirements and run the install hook, then restart. For manual setup or if Manager still shows the previous version, download `node.zip`, the wheel, the source archive and `SHA256SUMS` from the [2.0.0 release](https://github.com/TwelveNights/ComfyUI-nunchaku-rocm/releases/tag/v2.0.0). Before updating, save the existing node folder **outside** `custom_nodes`, along with the matching backend wheel, package list and any local edits. Keep your models and outputs in place.

Keep exactly one active copy, including any aliases, symlinks or backend source mirrors. Preserve the folder name on upgrade. An existing Git checkout can use the matching local revision instead of extracting an archive over local edits. Keep your original installation method for future updates.

## Manual installation on Linux

From the ComfyUI root, point `D` at the local artifacts. Use your actual node directory for `P`. Start with an empty directory on a clean install. The extraction step overwrites matching files on an upgrade, so first check the backup and any modified files.

```sh
D=/absolute/path/to/artifacts
P=custom_nodes/comfyui-nunchaku-rocm
(cd "$D" && sha256sum -c SHA256SUMS)
python -m zipfile -e "$D/node.zip" "$P"
python "$P/preflight.py" --constraints /tmp/quant-rocm-pins.txt
python -m pip install -c /tmp/quant-rocm-pins.txt "$D/nunchaku_rocm-2.0.0-py3-none-any.whl" -r "$P/requirements.txt"
python "$P/install.py"
python -m pip check
python "$P/preflight.py" --template flux.2-klein-4b
```

The pins file must be new. It protects installed torch, torchvision, Triton and ROCm packages. An unsatisfiable constraint is a reason to check the environment before proceeding. For offline installation use `--no-index --find-links /path/to/wheelhouse` with all dependencies present. For source installation use the standalone checkout in place of the ZIP. Install the backend from its wheel or local project directory.

## Windows portable

Run in PowerShell from the portable root. Keep the existing custom node directory name. The pins file must be new.

```powershell
$py = ".\python_embeded\python.exe"
$p = ".\ComfyUI\custom_nodes\comfyui-nunchaku-rocm"
$d = "C:\path\to\artifacts"
Get-FileHash "$d\node.zip", "$d\nunchaku_rocm-2.0.0-py3-none-any.whl"
& $py -s -m zipfile -e "$d\node.zip" $p
& $py -s "$p\preflight.py" --constraints .\quant-rocm-pins.txt
& $py -s -m pip install -c .\quant-rocm-pins.txt "$d\nunchaku_rocm-2.0.0-py3-none-any.whl" -r "$p\requirements.txt"
& $py -s "$p\install.py"
& $py -s -m pip check
& $py -s "$p\preflight.py" --template flux.2-klein-4b
```

Compare the hashes with `SHA256SUMS`. The hook can fetch missing components. For offline use, supply them in advance. The RX 7800 XT test environment paired PyTorch 2.15 ROCm 10.2 with triton-windows 3.9 and matching SDK development files. `windows_setup.py` holds compatibility hints for older pairs. Confirm the installed versions instead of forcing that combination. Check `include/Python.h` and `libs/python312.lib` next to Python 3.12. Use the matching minor version for other Python builds. The SDK should include HIP headers. Triton may compile a launcher on first use. Current SDK wheels supply the runtime, and the pack supplies the SDK include directory during Triton driver initialization on first GPU use. It removes the temporary search path even if compilation fails.

## Recovery

* **Missing models** — run `preflight.py --template NAME` without the JSON suffix. It reads local model headers and reports links without downloading. Use `--comfy PATH` for a checkout outside ComfyUI or `--extra-model-paths FILE` for an additional YAML file. Header validation checks length and structure. Add `--verify` to stream-check sizes and SHA-256 against the pinned [source catalog](sources.json). This reads each selected file in full and never replaces a file. Other revisions may have different digests. Check local exports against their own reports.
* **Interrupted downloads** — keep incomplete data outside the model directories. Resume from the same pinned revision with `curl -fL -C - -o file.part "$URL"` when ranges are supported. Verify the SHA-256 and rename the completed file to the name in the graph. Respect model access conditions. Browser downloads may keep the remote basename.
* **Duplicate nodes, missing Quant ROCm or an import error** — check `preflight.py`, the startup import log and `python -c "import nunchaku; print(nunchaku.__file__)"`. Inspect shadowing source trees and installed packages. A clean environment is safest for a package namespace collision.
* **Layout error** — use the inspector and the matching graph. Legacy NVFP4 uses emulation. GGUF, mixed W8A16 and TensorWise INT8 need appropriate runtimes. Forcing an INT4 kernel cannot convert those weights.
* **Compiler or memory failure** — close the private server, verify the SDK, then retry in default memory mode with batch one. Set `NUNCHAKU_NATIVE_GEMM=0` only in the launching shell to isolate a gfx11 kernel issue. Triton still needs a compatible AMD installation.
* **Rollback** — stop ComfyUI, move the candidate folder out of `custom_nodes`, restore the complete backup under its original name and reinstall the saved backend wheel under the saved constraints. Run the restored hook, restart and open one original graph. Remove any temporary launch flags. A 1.3 installation cannot load new 2.0 node IDs.
