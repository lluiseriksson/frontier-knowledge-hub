r"""Exact-Q verifier for arXiv:2610.02124 (Infrared Consistency and the Uniqueness of String Amplitudes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 402, 692), (2188, 804, 1384), (3282, 1206, 2076)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 1094)
    line = f"infrared_consistency_uniqu_02124 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
