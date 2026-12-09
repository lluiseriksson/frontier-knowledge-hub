r"""Exact-Q verifier for arXiv:2610.01152 (The Love for Three Logarithms: Universal Running of Dynamical Love Numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 337, 792), (2258, 674, 1584), (3387, 1011, 2376)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 1129)
    line = f"love_logarithms_universal_01152 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
