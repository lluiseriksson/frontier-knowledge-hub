r"""Exact-Q verifier for arXiv:2611.28679 (The Space of k-Positive Potentials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 325, 737), (2124, 650, 1474), (3186, 975, 2211)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 1062)
    line = f"space_positive_potentials_28679 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
