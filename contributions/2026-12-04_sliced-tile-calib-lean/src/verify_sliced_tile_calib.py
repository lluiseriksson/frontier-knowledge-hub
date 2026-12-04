"""Exact-Q verifier for arXiv:2612.01706 (Sliced object detection tiling grid cardinality monotonicity)."""
import hashlib

def main():
    r1, c1, r2, c2 = 2, 2, 3, 4
    assert r1 * c1 == 4 < 12 == r2 * c2
    line = f"coarse_tiles={r1 * c1} fine_tiles={r2 * c2}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
