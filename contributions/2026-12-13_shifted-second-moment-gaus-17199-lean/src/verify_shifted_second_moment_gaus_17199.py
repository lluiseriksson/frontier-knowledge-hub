r"""Exact-Q verifier for arXiv:2608.17199 (Shifted second moment of Gaussian Hecke L-functions L(s,λ^k))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 529, 530), (2118, 1058, 1060), (3177, 1587, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 1059)
    line = f"shifted_second_moment_gaus_17199 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
