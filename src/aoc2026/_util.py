from collections.abc import Sequence
from pathlib import Path


def read_input(base_name: str) -> Sequence[str]:
    path = Path(__file__).parent / "../../inputs" / base_name
    if not path.exists():
        raise ValueError(
            f"Could not find the expected input file at path {path.resolve()}"
        )
    return path.read_text().strip().splitlines()
