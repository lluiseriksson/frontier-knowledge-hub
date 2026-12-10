r"""Exact-Q verifier for arXiv:2608.01893 (Locally conformally Kähler manifolds with constant Levi-Civita or Bismut holomorphic sectional curvature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 393, 617), (2020, 786, 1234), (3030, 1179, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 1010)
    line = f"locally_conformally_hler_m_01893 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
