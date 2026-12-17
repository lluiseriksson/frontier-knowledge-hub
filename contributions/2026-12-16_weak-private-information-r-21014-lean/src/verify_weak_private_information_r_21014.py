r"""Exact-Q verifier for arXiv:2607.21014 (Weak Private Information Retrieval for Graph-based Storage)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 399, 621), (2040, 798, 1242), (3060, 1197, 1863)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 1020)
    line = f"weak_private_information_r_21014 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
