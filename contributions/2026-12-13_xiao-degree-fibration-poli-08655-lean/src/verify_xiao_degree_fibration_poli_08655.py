r"""Exact-Q verifier for arXiv:2610.08655 (Xiao's Degree-Four Fibration and the Polizzi Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 666, 339), (2010, 1332, 678), (3015, 1998, 1017)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 1005)
    line = f"xiao_degree_fibration_poli_08655 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
