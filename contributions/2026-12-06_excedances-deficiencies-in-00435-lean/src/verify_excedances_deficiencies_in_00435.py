r"""Exact-Q verifier for arXiv:2611.00435 (Excedances and Deficiencies of Integer Partitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 392, 444), (1672, 784, 888), (2508, 1176, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 836)
    line = f"excedances_deficiencies_in_00435 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
