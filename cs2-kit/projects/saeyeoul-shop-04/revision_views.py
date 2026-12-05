"""Render matched revision views from kit outputs using the existing eye renderer."""
import argparse
from pathlib import Path
import subprocess

PROJECTS = Path(__file__).resolve().parents[1]
EYE = PROJECTS / "korean-detached" / "eye_render.py"
VIEWS = {
    "saeyeoul-shop-04": ("SaeyeoulShop04_L1_3x2", {
        "front": ("0,-13,1.6", "0,0,4.45", "23"),
        "corner": ("19,-13,1.6", "4,3.2,4.3", "23"),
        "rear": ("15,29,10", "0,10,6.8", "27"),
        "roof": ("-17,26,25", "0,6.3,12.9", "33"),
        "sign": ("9,-9,1.6", "4.5,0,4.15", "32"),
        "exhaust": ("9,19,14.7", "5.18,12,12.30", "48"),
    }),
    "korean-detached": ("SintanjinHouse04_L1_2x2", {
        "front": ("0,-10,1.6", "0,0,3.15", "26"),
        "corner": ("12,-11,1.6", "0,3.5,3.7", "32"),
        "rear": ("10,23,6.2", "0,9.4,4.2", "30"),
        "roof": ("-11,19,17", "0,5.0,6.3", "36"),
        "sills": ("1,-7,2.4", "1.0,0,4.10", "43"),
    }),
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("blender", type=Path)
    parser.add_argument("project", choices=VIEWS)
    parser.add_argument("phase", choices=("before", "after"))
    parser.add_argument("--source", type=Path)
    parser.add_argument("--view")
    args = parser.parse_args()
    asset, views = VIEWS[args.project]
    project = PROJECTS / args.project
    blend = (args.source or project / "output" / asset) / f"{asset}.blend"
    target = project / "previews" / "revision_04"
    target.mkdir(parents=True, exist_ok=True)
    selected = {args.view: views[args.view]} if args.view else views
    for name, (cam, look, lens) in selected.items():
        output = target / f"{args.phase}_{name}.png"
        subprocess.run([str(args.blender), "-b", str(blend), "--threads", "4",
                        "--python-exit-code", "1", "--python", str(EYE), "--",
                        str(output), cam, look, "day", lens],
                       check=True, stdout=subprocess.DEVNULL)
        if not output.is_file():
            raise RuntimeError(f"Blender did not create {output}")
        print(output, flush=True)


if __name__ == "__main__":
    main()
