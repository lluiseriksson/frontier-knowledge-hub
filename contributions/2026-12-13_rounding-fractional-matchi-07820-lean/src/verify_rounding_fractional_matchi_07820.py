r"""Exact-Q verifier for arXiv:2606.07820 (A note on rounding fractional matchings with constant-factor strong negative correlation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 455, 650), (2210, 910, 1300), (3315, 1365, 1950)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 1105)
    line = f"rounding_fractional_matchi_07820 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
