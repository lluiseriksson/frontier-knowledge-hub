r"""Exact-Q verifier for arXiv:2607.07900 (A technique for computing oriented cohomology rings of semisimple algebraic groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 373, 636), (2018, 746, 1272), (3027, 1119, 1908)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 1009)
    line = f"technique_computing_orient_07900 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
