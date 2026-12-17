import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REQUIRED_SOURCE_FIELDS = (
    "source_commit:",
    "audited_at:",
    "license:",
    "compatibility:",
)
CORE_FILES = (
    "AGENTS.md",
    "README.md",
    "MANIFEST.yaml",
    "docs/architecture.md",
    "docs/token-optimization.md",
    "skills/README.md",
)


def validate_repository(root: Path) -> list[str]:
    errors = []
    manifest_path = root / "MANIFEST.yaml"
    if not manifest_path.is_file():
        return ["Missing MANIFEST.yaml"]

    text = manifest_path.read_text(encoding="utf-8")
    if re.search(r"repository:\s+hhttps://", text):
        errors.append("MANIFEST.yaml contains a malformed source URL")

    source_section = text.split("sources:", 1)[1].split("policies:", 1)[0]
    source_ids = re.findall(r"^  - id:\s*(\S+)\s*$", source_section, re.MULTILINE)
    if len(source_ids) != 9:
        errors.append(f"Expected 9 sources, found {len(source_ids)}")

    for source_id in source_ids:
        block = re.search(
            rf"  - id:\s*{re.escape(source_id)}\s*$([\s\S]*?)(?=^  - id:|\Z)",
            source_section,
            re.MULTILINE,
        )
        if block is None:
            errors.append(f"Missing source block: {source_id}")
            continue
        for field in REQUIRED_SOURCE_FIELDS:
            if field not in block.group(1):
                errors.append(f"{source_id}: missing {field}")

    for relative_path in CORE_FILES:
        if not (root / relative_path).is_file():
            errors.append(f"Missing core file: {relative_path}")

    return errors


def main() -> int:
    errors = validate_repository(ROOT)
    if errors:
        print("Validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1
    print("Validation passed: core manifest and documentation are complete.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
