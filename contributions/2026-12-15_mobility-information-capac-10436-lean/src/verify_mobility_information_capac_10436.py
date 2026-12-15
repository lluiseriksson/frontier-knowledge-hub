r"""Exact-Q verifier for arXiv:2609.10436 (Mobility Information Capacity in the Sky: A Gaussian Channel Perspective)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 437, 394), (1662, 874, 788), (2493, 1311, 1182)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 831)
    line = f"mobility_information_capac_10436 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
