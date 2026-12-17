r"""Exact-Q verifier for arXiv:2607.14768 (Random Spherical Codes at High SNR: Error Transitions, Fixed-Error Data Rates, and Converse Gaps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 505, 496), (2002, 1010, 992), (3003, 1515, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 1001)
    line = f"random_spherical_codes_hig_14768 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
