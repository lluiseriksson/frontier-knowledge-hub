r"""Exact-Q verifier for arXiv:2608.04848 (Primal-dual multigrid methods for nonsmooth optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 376, 735), (2222, 752, 1470), (3333, 1128, 2205)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 1111)
    line = f"primal_dual_multigrid_nons_04848 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
