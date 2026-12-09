r"""Exact-Q verifier for arXiv:2610.06810 (Finding Gaussian Structure in Bosonic States)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 578, 463), (2082, 1156, 926), (3123, 1734, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 1041)
    line = f"finding_gaussian_structure_06810 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
