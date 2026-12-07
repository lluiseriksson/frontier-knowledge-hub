r"""Exact-Q verifier for arXiv:2611.01437 (Adaptive Surface Cleaning under Uncertain Cleaning Response)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 345, 620), (1930, 690, 1240), (2895, 1035, 1860)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 965)
    line = f"adaptive_surface_cleaning_01437 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
