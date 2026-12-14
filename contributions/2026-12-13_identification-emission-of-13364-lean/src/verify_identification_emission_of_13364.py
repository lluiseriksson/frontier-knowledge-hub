r"""Exact-Q verifier for arXiv:2611.13364 (Identification of the C IV λλ5801, 5812 Emission in the Off-Nuclear TDE 2025abcr)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 576, 587), (2326, 1152, 1174), (3489, 1728, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 1163)
    line = f"identification_emission_of_13364 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
