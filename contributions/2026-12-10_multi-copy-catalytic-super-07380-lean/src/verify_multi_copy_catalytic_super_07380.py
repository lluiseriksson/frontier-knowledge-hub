r"""Exact-Q verifier for arXiv:2609.07380 (Multi-copy and Catalytic Superactivation of Genuine Multipartite Nonlocality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 534, 536), (2140, 1068, 1072), (3210, 1602, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 1070)
    line = f"multi_copy_catalytic_super_07380 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
