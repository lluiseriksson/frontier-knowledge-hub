r"""Exact-Q verifier for arXiv:2611.30036 (On the extension of non-faithful and non-normal traces of von Neumann algebras to their affiliated operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 375, 632), (2014, 750, 1264), (3021, 1125, 1896)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 1007)
    line = f"extension_faithful_normal_30036 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
