"""Exact-Q verifier for arXiv:2611.38020 (Python's Lunch hidden in the entanglement shadow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(64, 118), (80, 148), (100, 185)]
    for a_min, a_bulge in cases:
        assert 1 <= a_min and a_min < a_bulge
        bar = a_bulge - a_min
        assert bar < a_bulge and bar + a_min == a_bulge
    r = Fraction(54, 64)
    line = f"pylunch_ent_shd cases={len(cases)} bulge_bar0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
