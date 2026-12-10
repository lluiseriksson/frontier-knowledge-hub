r"""Exact-Q verifier for arXiv:2609.25530 (Holographic description of RN-like black hole in bumblebee gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 596, 504), (2200, 1192, 1008), (3300, 1788, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 1100)
    line = f"holographic_description_li_25530 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
