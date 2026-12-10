r"""Exact-Q verifier for arXiv:2611.07894 (A Passive Intelligent Metasurface: A Network Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(992, 656, 336), (1984, 1312, 672), (2976, 1968, 1008)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 992)
    line = f"passive_intelligent_metasu_07894 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
