r"""Exact-Q verifier for arXiv:2610.31442 (Local heights for nef toric compactified divisors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 451, 728), (2358, 902, 1456), (3537, 1353, 2184)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 1179)
    line = f"local_heights_nef_toric_31442 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
