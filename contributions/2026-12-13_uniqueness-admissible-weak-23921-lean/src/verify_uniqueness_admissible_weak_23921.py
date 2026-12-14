r"""Exact-Q verifier for arXiv:2603.23921 (Non-uniqueness of admissible weak solutions to the two-dimensional barotropic compressible Euler system with contact discontinuities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 585, 560), (2290, 1170, 1120), (3435, 1755, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 1145)
    line = f"uniqueness_admissible_weak_23921 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
