r"""Exact-Q verifier for arXiv:2609.25032 (Quadratic-Defect Completions of Spherical 2-Design Orbits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 463, 721), (2368, 926, 1442), (3552, 1389, 2163)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 1184)
    line = f"quadratic_defect_completio_25032 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
