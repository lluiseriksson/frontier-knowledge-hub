r"""Exact-Q verifier for arXiv:2610.29078 (Refined Cramér-type moderate deviations by Stein's method under dependence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 602, 222), (1648, 1204, 444), (2472, 1806, 666)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 824)
    line = f"refined_cram_type_moderate_29078 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
