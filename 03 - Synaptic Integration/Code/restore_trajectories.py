from pathlib import Path
import shutil


def main():
    results = Path(__file__).resolve().parents[1] / "Results"
    parts = [results / f"simulation_trajectories.npz.part{i:02d}" for i in range(1, 4)]
    for part in parts:
        if not part.is_file():
            raise FileNotFoundError(part)
    output = results / "simulation_trajectories.npz"
    with output.open("wb") as target:
        for part in parts:
            with part.open("rb") as source:
                shutil.copyfileobj(source, target)
    print(output)


if __name__ == "__main__":
    main()
