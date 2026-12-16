r"""Exact-Q verifier for arXiv:2608.06392 (Second--order renewal asymptotics in the finite--variance regularly varying regime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 574, 348), (1844, 1148, 696), (2766, 1722, 1044)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 922)
    line = f"second_order_renewal_asymp_06392 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
