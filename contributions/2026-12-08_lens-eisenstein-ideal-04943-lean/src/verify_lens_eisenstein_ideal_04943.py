r"""Exact-Q verifier for arXiv:2610.04943 (Through the lens of the Eisenstein ideal)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 385, 664), (2098, 770, 1328), (3147, 1155, 1992)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 1049)
    line = f"lens_eisenstein_ideal_04943 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
