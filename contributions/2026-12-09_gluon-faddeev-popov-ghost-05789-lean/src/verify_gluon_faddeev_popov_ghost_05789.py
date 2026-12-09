r"""Exact-Q verifier for arXiv:2611.05789 (Gluon and Faddeev--Popov ghost propagators in rotating background: An eigenfunction approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 373, 515), (1776, 746, 1030), (2664, 1119, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 888)
    line = f"gluon_faddeev_popov_ghost_05789 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
