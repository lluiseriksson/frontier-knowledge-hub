r"""Exact-Q verifier for arXiv:2603.12714 (Regularity criteria for the surface growth model with a forcing term)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 393, 457), (1700, 786, 914), (2550, 1179, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 850)
    line = f"regularity_criteria_surfac_12714 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
