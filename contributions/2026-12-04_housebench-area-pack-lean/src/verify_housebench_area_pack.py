"""Exact-Q verifier for arXiv:2612.01873 (HouseBench generated floor-plan room-area footprint bound)."""
import hashlib

def main():
    rooms = [24, 18, 14, 12, 8]
    used = sum(rooms)
    envelope = 90
    assert used == 76 <= envelope and envelope - used == 14
    line = f"used_area={used} envelope={envelope} circulation={envelope - used}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
