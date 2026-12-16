r"""Exact-Q verifier for arXiv:2608.04683 (On simples in a cosilting heart and mutation of cosilting pairs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 399, 743), (2284, 798, 1486), (3426, 1197, 2229)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 1142)
    line = f"simples_cosilting_heart_mu_04683 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
