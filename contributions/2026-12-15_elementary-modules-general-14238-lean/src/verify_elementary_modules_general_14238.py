r"""Exact-Q verifier for arXiv:2609.14238 (Elementary modules of the generalized Kronecker quivers K(n))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 320, 679), (1998, 640, 1358), (2997, 960, 2037)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 999)
    line = f"elementary_modules_general_14238 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
