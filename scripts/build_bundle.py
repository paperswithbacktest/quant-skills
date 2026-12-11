"""Build the canonical, deterministic, instruction-only skill bundle."""
import argparse
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def build_bundle(root=ROOT):
    entries = []
    for path in sorted((root / "skills").glob("*/SKILL.md")):
        content = path.read_bytes().decode("utf-8")
        match = re.match(r"\A---\nname: ([a-z0-9-]+)\ndescription: ([^\n]+)\n---\n", content)
        if not match or match[1] != path.parent.name:
            raise ValueError(f"invalid metadata: {path}")
        entries.append({"name": match[1], "description": match[2],
                        "content": content,
                        "sha256": hashlib.sha256(content.encode("utf-8")).hexdigest()})
    if not entries:
        raise ValueError("no skills")
    return {"schema_version": 1, "skills": entries}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(build_bundle(), ensure_ascii=False,
                                      sort_keys=True, indent=2) + "\n",
                           encoding="utf-8")
