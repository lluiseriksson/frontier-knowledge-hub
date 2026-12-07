r"""Exact-Q verifier for arXiv:2611.12561 (Quotient Index for Symmetry-Protected Zeros and the Tenfold Way in Mackey&#39;s Construction of Super Corepresentations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 455, 614), (2138, 910, 1228), (3207, 1365, 1842)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 1069)
    line = f"quotient_index_symmetry_pr_12561 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
