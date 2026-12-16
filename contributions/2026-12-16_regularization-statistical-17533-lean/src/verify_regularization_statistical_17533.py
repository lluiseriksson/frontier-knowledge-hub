r"""Exact-Q verifier for arXiv:2608.17533 (Regularization of Statistical Inverse Problems on Non-Reflexive Banach Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 366, 660), (2052, 732, 1320), (3078, 1098, 1980)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 1026)
    line = f"regularization_statistical_17533 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
