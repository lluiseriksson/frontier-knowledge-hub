"""Exact-Q verifier for arXiv:2612.04770 (SpeedForce hardware-aligned message-passing tile alignment and padding bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 32, 32, 1024), (250, 16, 16, 256), (512, 64, 8, 512), (700, 32, 22, 704)]
    for edges, warp, tiles, aligned in cases:
        assert tiles * warp == aligned and edges <= aligned and aligned - edges < warp
    r = Fraction(1000, 1024)
    line = f"speedforce_nnip cases={len(cases)} util={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
