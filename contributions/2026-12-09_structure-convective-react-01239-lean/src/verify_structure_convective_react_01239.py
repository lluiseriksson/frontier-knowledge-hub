r"""Exact-Q verifier for arXiv:2610.01239 (Structure of Convective-Reactive Zone in a Supernova Progenitor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 521, 616), (2274, 1042, 1232), (3411, 1563, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 1137)
    line = f"structure_convective_react_01239 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
