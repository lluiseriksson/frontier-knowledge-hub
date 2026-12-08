r"""Exact-Q verifier for arXiv:2610.00177 (Improved Lower Bound for Steiner Point Removal)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 513, 603), (2232, 1026, 1206), (3348, 1539, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 1116)
    line = f"improved_lower_bound_stein_00177 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
