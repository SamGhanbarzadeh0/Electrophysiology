from hashlib import sha256
from pathlib import Path


def main():
    results = Path(__file__).resolve().parents[1] / "Results"
    target = results / "simulation_trajectories.npz"
    parts = [results / f"{target.name}.part{i:02d}" for i in range(1, 7)]
    data = b"".join(part.read_bytes() for part in parts)
    expected = "d0e004ab620b394240b292d4d51dd33fb90adac086617b735cd00b164c505e63"
    if sha256(data).hexdigest() != expected:
        raise ValueError("The reconstructed archive does not match the original file.")
    target.write_bytes(data)
    print(f"Saved {target}")


if __name__ == "__main__":
    main()
