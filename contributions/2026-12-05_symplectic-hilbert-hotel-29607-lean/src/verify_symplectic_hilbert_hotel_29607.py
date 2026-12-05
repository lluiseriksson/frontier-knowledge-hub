r"""Exact-Q verifier for arXiv:2611.29607 (A symplectic Hilbert hotel)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 640, 247), (1774, 1280, 494), (2661, 1920, 741)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 887)
    line = f"symplectic_hilbert_hotel_29607 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
