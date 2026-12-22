"""One image: a cat working the night shift at a convenience store.

Entry for the make.fun bounty 'One Image: A Cat Working the Night
Shift at a Convenience Store' (gemsen, December 2026 run). The
brief asks for one square 1024x1024 picture of a cat working the
night shift as the cashier of a convenience store, with the joke
landing in a single glance: a small cat in charge of the whole
store at 3 a.m., sitting at the till like it has done this job
for years, with the checkout counter, the store setting and one
concrete comic detail all clearly visible.

The picture chosen here gives the cat a tiny uniform vest and a
blank name tag, one paw resting on the barcode scanner it can
only just reach, snack shelves glowing behind the counter, and
one sleepy customer holding a cup noodle as the only other soul
in the store. No text appears anywhere in the image, because the
brief wants the comedy read from the scene itself: the cat is
not visiting the store, the cat is the store, at 3 a.m. sharp.
"""

from pathlib import Path

HERE = Path(__file__).resolve().parent


def scene_checklist() -> tuple:
    """Return the concrete details the single glance must read.

    The cat at the till, the tiny uniform, the paw on the scanner,
    the snack shelves and the sleepy customer. Five details, listed
    so a later image swap that loses one of them is a visible
    downgrade of the joke, not a quieter version of the same cat.
    """
    return (
        "cat at the checkout till",
        "tiny uniform vest and blank name tag",
        "paw on the barcode scanner",
        "shelves of snacks behind the counter",
        "one sleepy customer with a cup noodle",
    )


def image_is_ready(path: Path) -> bool:
    """Check the bundled picture exists and stays under 1 MiB.

    The bounty takes one square picture, and past image entries
    in this pipeline were delivered as a PNG under one mebibyte,
    so the file is checked for presence and size here rather
    than trusted, because a missing asset fails everything.
    """
    return path.exists() and 0 < path.stat().st_size < 1024 * 1024


def shift_hour() -> str:
    """Return the hour that makes the scene a night shift.

    Three in the morning, when the store is empty enough for one
    cat to be the entire staff and awake enough, barely, to scan
    a single cup noodle without calling a manager who is also it.
    """
    return "3 a.m."


def main() -> None:
    assert shift_hour() == "3 a.m."
    src = HERE / "entry.png"
    assert image_is_ready(src), "the night-shift cat picture must be ready"
    assert len(scene_checklist()) == 5
    out = Path("/output/entry.png")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(src.read_bytes())
    print(f"wrote {out} from {src.name}: {src.stat().st_size} bytes")


if __name__ == "__main__":
    main()
