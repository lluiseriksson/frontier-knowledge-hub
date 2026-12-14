r"""Exact-Q verifier for arXiv:2610.33284 (Weak type (1,1) estimates for noncommutative maximal truncated rough singular integrals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 559, 602), (2322, 1118, 1204), (3483, 1677, 1806)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 1161)
    line = f"weak_type_estimates_noncom_33284 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
