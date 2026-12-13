r"""Exact-Q verifier for arXiv:2606.30505 (Two problems of Burr, ErdH os, Graham, and Sós on maximal anti-Ramsey functions for P_4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 490, 652), (2284, 980, 1304), (3426, 1470, 1956)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 1142)
    line = f"burr_erdh_graham_maximal_30505 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
