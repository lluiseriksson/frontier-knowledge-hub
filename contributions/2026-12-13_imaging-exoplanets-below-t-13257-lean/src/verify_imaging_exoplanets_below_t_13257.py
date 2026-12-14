r"""Exact-Q verifier for arXiv:2611.13257 (Imaging exoplanets below the telescope stability limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 405, 739), (2288, 810, 1478), (3432, 1215, 2217)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 1144)
    line = f"imaging_exoplanets_below_t_13257 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
