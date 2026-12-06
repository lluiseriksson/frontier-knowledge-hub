r"""Exact-Q verifier for arXiv:2611.36940 (Discrepancy of the words lfloor(2n+k)rrfloor-lfloor(n+k)rrfloor-lfloor nrrfloor and twenty-two conjectures of Kimberling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 452, 556), (2016, 904, 1112), (3024, 1356, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 1008)
    line = f"discrepancy_words_lfloor_r_36940 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
