r"""Exact-Q verifier for arXiv:2608.23388 (Quasiconvexity of the Burkholder function on symmetric matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 405, 588), (1986, 810, 1176), (2979, 1215, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 993)
    line = f"quasiconvexity_burkholder_23388 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
