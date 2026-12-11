"""Build a reproducible ZIP of the reviewed plugin contents, with no secrets."""
import argparse
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
MANIFESTS = ("plugin.json", "mcp.json", ".mcp.json",
             ".claude-plugin/plugin.json", ".codex-plugin/plugin.json",
             ".claude-plugin/marketplace.json", ".agents/plugins/marketplace.json",
             "assets/icon.png", "README.md", "LICENSE")


def build_plugin(output, root=ROOT):
    paths = [root / name for name in MANIFESTS]
    # Only instruction files, not arbitrary local resources, scripts or data.
    paths += sorted((root / "skills").glob("*/SKILL.md"))
    output = Path(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(output, "w", compression=ZIP_DEFLATED) as archive:
        for path in sorted(paths, key=lambda p: p.relative_to(root).as_posix()):
            if path.is_symlink() or not path.is_file() or not path.resolve().is_relative_to(root.resolve()):
                raise ValueError(f"unsafe or missing plugin file: {path}")
            info = ZipInfo(path.relative_to(root).as_posix(), date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, path.read_bytes())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    build_plugin(parser.parse_args().output)
