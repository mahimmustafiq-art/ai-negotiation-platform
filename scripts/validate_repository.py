from pathlib import Path
import re
import sys
from urllib.parse import urlsplit

REQUIRED_FILES = (
    "README.md",
    "AI_Negotiation_Platform_Architecture.md",
    "AI_Negotiation_Platform_Benchmark_Summary.md",
    "AI_Negotiation_Platform_Demo_Data.md",
)

LINK_PATTERN = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")


def validate_repository(root: Path) -> list[str]:
    errors = []

    for filename in REQUIRED_FILES:
        document = root / filename

        if not document.is_file():
            errors.append(f"Missing required document: {filename}")
            continue

        in_fence = False

        for number, line in enumerate(
            document.read_text(encoding="utf-8").splitlines(), 1
        ):
            if line.strip().startswith("```"):
                in_fence = not in_fence
                continue

            if in_fence:
                continue

            for raw_target in LINK_PATTERN.findall(line):
                target = raw_target.split()[0].strip("<>")
                parsed = urlsplit(target)

                if (
                    not target
                    or parsed.scheme
                    or target.startswith("#")
                    or target.startswith("//")
                ):
                    continue

                local_target = parsed.path
                if not local_target:
                    continue

                if not (document.parent / local_target).exists():
                    errors.append(
                        f"{filename}:{number}: broken local link: {local_target}"
                    )

        if in_fence:
            errors.append(f"{filename}: unclosed fenced code block")

    obsolete_file = root / "AI_Negotiation_Platform_Benchmark_Summary.md.txt"
    if obsolete_file.exists():
        errors.append(
            "Obsolete benchmark filename still exists: "
            "AI_Negotiation_Platform_Benchmark_Summary.md.txt"
        )

    return errors


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    errors = validate_repository(root)

    if errors:
        for error in errors:
            print(f"FAIL: {error}")
        return 1

    print("PASS: Required documents, local links, and code fences validated.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
