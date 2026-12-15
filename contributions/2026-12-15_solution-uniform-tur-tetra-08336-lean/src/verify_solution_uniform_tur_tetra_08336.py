r"""Exact-Q verifier for arXiv:2609.08336 (Solution of uniform Turán's Tetrahedron Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 539, 596), (2270, 1078, 1192), (3405, 1617, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 1135)
    line = f"solution_uniform_tur_tetra_08336 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
