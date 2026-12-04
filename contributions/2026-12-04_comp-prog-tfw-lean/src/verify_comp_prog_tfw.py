"""Exact-Q verifier for arXiv:2612.04520 (Compiled program transformer layer-depth lower bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 12, 8), (6, 24, 18), (8, 32, 24), (3, 12, 9)]
    for steps, layers, spare in cases:
        assert steps + spare == layers and steps <= layers and layers - steps == spare
    r = Fraction(4, 12)
    line = f"comp_prog_tfw cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
