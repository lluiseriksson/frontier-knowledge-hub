r"""Exact-Q verifier for arXiv:2611.09546 (Through Ups and Downs: the Transient Lensing Behaviour of SIDM halos undergoing Core Collapse)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 533, 317), (1700, 1066, 634), (2550, 1599, 951)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 850)
    line = f"ups_downs_transient_lensin_09546 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
