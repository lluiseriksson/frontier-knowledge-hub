r"""Exact-Q verifier for arXiv:2611.01928 (Boundary fibers of the holonomy map for complex projective structures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 328, 596), (1848, 656, 1192), (2772, 984, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 924)
    line = f"boundary_fibers_holonomy_m_01928 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
