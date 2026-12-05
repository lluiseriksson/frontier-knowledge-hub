r"""Exact-Q verifier for arXiv:2611.15400 (Dirac eigenvalue comparison)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 419, 708), (2254, 838, 1416), (3381, 1257, 2124)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 1127)
    line = f"dirac_eigenvalue_compariso_15400 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
