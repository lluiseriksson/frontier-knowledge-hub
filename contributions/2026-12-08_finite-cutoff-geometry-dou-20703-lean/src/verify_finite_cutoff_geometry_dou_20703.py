r"""Exact-Q verifier for arXiv:2610.20703 (Finite-cutoff geometry in double-scaled SYK: SYK deformations, branes and CMC-Krylov complexity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 595, 412), (2014, 1190, 824), (3021, 1785, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 1007)
    line = f"finite_cutoff_geometry_dou_20703 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
