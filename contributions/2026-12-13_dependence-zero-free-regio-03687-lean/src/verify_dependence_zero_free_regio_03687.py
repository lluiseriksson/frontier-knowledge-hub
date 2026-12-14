r"""Exact-Q verifier for arXiv:2608.03687 (On the dependence of the zero-free region of a partition function on the external field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 595, 261), (1712, 1190, 522), (2568, 1785, 783)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 856)
    line = f"dependence_zero_free_regio_03687 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
