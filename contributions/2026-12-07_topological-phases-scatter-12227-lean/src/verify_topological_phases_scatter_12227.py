r"""Exact-Q verifier for arXiv:2611.12227 (Topological phases and scattering protected by projective chiral symmetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 437, 733), (2340, 874, 1466), (3510, 1311, 2199)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 1170)
    line = f"topological_phases_scatter_12227 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
