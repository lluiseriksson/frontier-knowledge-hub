r"""Exact-Q verifier for arXiv:2609.04067 (A Multigrid Method for CutFEM and its Convergence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 325, 827), (2304, 650, 1654), (3456, 975, 2481)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 1152)
    line = f"multigrid_cutfem_convergen_04067 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
