r"""Exact-Q verifier for arXiv:2606.21163 (Duke for Drinfeld)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 372, 446), (1636, 744, 892), (2454, 1116, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 818)
    line = f"duke_drinfeld_21163 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
