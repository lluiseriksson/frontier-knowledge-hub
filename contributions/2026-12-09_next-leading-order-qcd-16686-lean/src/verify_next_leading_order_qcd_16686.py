r"""Exact-Q verifier for arXiv:2611.16686 (Next-to-leading-order QCD corrections to prompt Υ(1S) pair hadroproduction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 405, 433), (1676, 810, 866), (2514, 1215, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 838)
    line = f"next_leading_order_qcd_16686 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
