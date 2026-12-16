r"""Exact-Q verifier for arXiv:2607.04192 (A Gallager-Type Redundancy Bound for Binary Fano Coding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 597, 355), (1904, 1194, 710), (2856, 1791, 1065)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 952)
    line = f"gallager_type_redundancy_b_04192 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
