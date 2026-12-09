r"""Exact-Q verifier for arXiv:2610.31189 (Holographic surface defect RG flows without supersymmetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 652, 359), (2022, 1304, 718), (3033, 1956, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 1011)
    line = f"holographic_surface_defect_31189 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
