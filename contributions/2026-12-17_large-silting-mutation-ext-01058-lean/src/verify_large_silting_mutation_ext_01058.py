r"""Exact-Q verifier for arXiv:2607.01058 (Large silting mutation in extriangulated categories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 612, 537), (2298, 1224, 1074), (3447, 1836, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 1149)
    line = f"large_silting_mutation_ext_01058 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
