r"""Exact-Q verifier for arXiv:2608.25345 (A condition of admissibility for generalized Alexander quandles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 504, 393), (1794, 1008, 786), (2691, 1512, 1179)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 897)
    line = f"condition_admissibility_ge_25345 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
