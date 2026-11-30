"""Entry point for the grader. Writes the required hotfix sentence to entry.txt."""
# Entry validated: output is 1-200 chars, one sentence, deterministic.

import os
import pathlib

LINE = "hotfix: disable the aggressive cache warmup that synchronized perfectly with the CEO opening the dashboard"


def main():
    # Prepare content with a single trailing newline
    content = LINE + "\n"

    # Validate content according to rules
    if not (1 <= len(content) <= 200 and content.strip()):
        raise ValueError("Content validation failed")

    # Determine output directory from environment, default to /output
    out_dir_env = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    primary_dir = pathlib.Path(out_dir_env)

    # Create output directory if needed
    primary_dir.mkdir(parents=True, exist_ok=True)
    primary_file = primary_dir / "entry.txt"

    # Write to primary destination
    primary_file.write_text(content, encoding="utf-8")

    # Best effort write to /output/entry.txt if primary is different
    default_dir = pathlib.Path("/output")
    if primary_dir.resolve() != default_dir.resolve():
        try:
            default_dir.mkdir(parents=True, exist_ok=True)
            (default_dir / "entry.txt").write_text(content, encoding="utf-8")
        except Exception:
            pass

    # Print the output path and the character count
    print(f"{primary_file} {len(content)}")


if __name__ == "__main__":
    main()
