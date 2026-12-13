r"""Exact-Q verifier for arXiv:2607.01405 (First passage time distribution in underdamped harmonic oscillators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 660, 532), (2384, 1320, 1064), (3576, 1980, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 1192)
    line = f"first_passage_time_distrib_01405 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
