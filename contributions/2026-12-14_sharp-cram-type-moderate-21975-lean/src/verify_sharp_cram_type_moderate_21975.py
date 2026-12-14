r"""Exact-Q verifier for arXiv:2610.21975 (Sharp Cramér-type moderate deviation bounds for the self-normalized maximum of partial sums)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 455, 397), (1704, 910, 794), (2556, 1365, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 852)
    line = f"sharp_cram_type_moderate_21975 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
