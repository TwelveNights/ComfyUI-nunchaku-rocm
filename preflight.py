"""Offline Manager install and template checks. Run with ComfyUI's own Python."""

import argparse
import hashlib
from importlib import metadata, util
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent


def versions():
    result = {}
    for dist in metadata.distributions():
        name = (dist.metadata["Name"] or "").lower().replace("_", "-")
        if name.startswith(("torch", "triton", "pytorch-triton", "rocm")) or name in (
            "diffusers", "nunchaku", "nunchaku-rocm", "transformers", "comfy-kitchen"
        ):
            result[name] = dist.version
    return result


def requirements(template):
    graph = json.loads(template.read_text(encoding="utf8"))
    seen = set()
    for node in graph["nodes"]:
        for item in node.get("properties", {}).get("models", []):
            key = item["directory"], item["name"]
            if key not in seen:
                seen.add(key)
                yield key[0], key[1], item["url"]
        if node["type"] == "QuantRocmLoader":
            name = node.get("widgets_values_named", {}).get("model_name", "")
            if name.endswith("-amd.safetensors") and ("diffusion_models", name) not in seen:
                seen.add(("diffusion_models", name))
                yield "diffusion_models", name, "Create locally with nunchaku.quantization (see docs/models.md)"


def verify_file(path, expected):
    if Path(path).stat().st_size != expected["bytes"]:
        return False
    digest = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(8 << 20), b""):
            digest.update(block)
    return digest.hexdigest() == expected["sha256"]


def check_template(comfy, extra_paths, template, verify=False):
    sys.path.insert(0, str(comfy))
    import folder_paths
    from safetensors import SafetensorError, safe_open
    from utils.extra_config import load_extra_path_config

    default = comfy / "extra_model_paths.yaml"
    if default.exists():
        load_extra_path_config(str(default))
    for extra in extra_paths:
        load_extra_path_config(str(extra))
    ok = True
    catalog = json.loads((ROOT / "docs/sources.json").read_text(encoding="utf8"))
    for folder, name, url in requirements(template):
        source = catalog.get(name)
        if source:
            url = f"https://huggingface.co/{source['repo']}/resolve/{source['revision']}/{source['path']}"
        path = folder_paths.get_full_path(folder, name)
        if not path:
            print(f"Missing models/{folder}/{name}\n  {url}")
            ok = False
            continue
        try:
            # Validate the header and file length, without allocating the tensor payloads.
            with safe_open(path, framework="pt") as archive:
                print(f"{path} ({len(archive.keys())} tensors)")
            if verify:
                if not source:
                    print("  Local export. Compare its inspect digest with your export report.")
                elif verify_file(path, source):
                    print("  SHA-256 verified", source["sha256"])
                else:
                    print(f"  Different file or revision. Expected SHA-256 {source['sha256']}\n  {url}")
                    ok = False
        except (OSError, ValueError, RuntimeError, SafetensorError) as exc:
            print(f"Unreadable {path} ({exc}). Resume the original download to a .part file and verify its SHA-256.")
            ok = False
    return ok


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--comfy", type=Path, default=ROOT.parents[1])
    ap.add_argument("--extra-model-paths", type=Path, action="append", default=[])
    ap.add_argument("--template", help="Installed workflow name, for example qwen-edit-2511-single")
    ap.add_argument("--verify", action="store_true", help="Hash the selected template's public files against the catalog")
    ap.add_argument("--constraints", type=Path, help="Write pins for installed GPU packages to a new file")
    args = ap.parse_args()
    if args.verify and not args.template:
        ap.error("--verify requires --template")
    packages = versions()
    if args.constraints:
        with args.constraints.open("x", encoding="utf8") as f:
            for name, version in sorted(packages.items()):
                if name.startswith(("torch", "triton", "pytorch-triton", "rocm")):
                    print(f"{name}=={version}", file=f)
        return 0
    print(sys.executable, sys.version.split()[0])
    print(json.dumps(packages, indent=2))
    backend = util.find_spec("nunchaku")
    print("Backend", backend.origin if backend else "missing")
    ok = True
    if "nunchaku" in packages or not packages.get("nunchaku-rocm", "").startswith("2.") or backend is None:
        print("Use one nunchaku-rocm 2.x installation. Check for upstream nunchaku or a shadowing editable checkout.")
        ok = False
    if sys.platform == "win32":
        sys.path.insert(0, str(ROOT))
        import windows_setup

        if windows_setup.check():
            ok = False
    if args.template:
        path = ROOT / "example_workflows" / (args.template + ".json")
        if path.parent != ROOT / "example_workflows" or not path.is_file():
            ap.error("Choose the name of a shipped template without the .json extension")
        ok = check_template(args.comfy.resolve(), args.extra_model_paths, path, args.verify) and ok
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
