from pathlib import Path
import hashlib


def main():
    results = Path(__file__).resolve().parents[1] / "Results"
    parts = [results / f"simulation_trajectories.npz.part{i:02}" for i in range(1, 13)]
    destination = results / "simulation_trajectories.npz"
    data = b"".join(part.read_bytes() for part in parts)
    expected = "a5e65cc5a14caa24ac7ee0cb5fb7d3d095b05bcebb4465967597abca1bf9ed4f"
    if hashlib.sha256(data).hexdigest() != expected:
        raise ValueError("Trajectory archive is incomplete or damaged.")
    destination.write_bytes(data)
    print(destination)


if __name__ == "__main__":
    main()
