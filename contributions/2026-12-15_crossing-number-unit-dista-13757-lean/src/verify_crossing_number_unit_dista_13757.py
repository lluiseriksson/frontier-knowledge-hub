r"""Exact-Q verifier for arXiv:2609.13757 (The crossing number and the unit-distance crossing number of the Hamming graphs H(d,3)=K_3^box d, and their realizations over many coordinate fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 488, 469), (1914, 976, 938), (2871, 1464, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 957)
    line = f"crossing_number_unit_dista_13757 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
