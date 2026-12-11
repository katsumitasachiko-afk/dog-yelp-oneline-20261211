import os
from pathlib import Path


ENTRY = (
    "4/5 stars. My ball fits under the fridge; my head doesn't. "
    "Terrible layout. I stay because she gets on all fours and growls at it with me."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes((ENTRY + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
