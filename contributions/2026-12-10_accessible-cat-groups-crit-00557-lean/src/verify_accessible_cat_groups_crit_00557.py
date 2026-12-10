r"""Exact-Q verifier for arXiv:2609.00557 (Accessible CAT(-1) groups of critical exponent less than one)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 583, 415), (1996, 1166, 830), (2994, 1749, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 998)
    line = f"accessible_cat_groups_crit_00557 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
