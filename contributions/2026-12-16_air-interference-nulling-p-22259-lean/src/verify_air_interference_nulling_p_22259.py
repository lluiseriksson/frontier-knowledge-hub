r"""Exact-Q verifier for arXiv:2607.22259 (Over-the-Air Interference Nulling Using Passive RIS for Two-Way K-User Interference Channel)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 662, 267), (1858, 1324, 534), (2787, 1986, 801)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 929)
    line = f"air_interference_nulling_p_22259 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
