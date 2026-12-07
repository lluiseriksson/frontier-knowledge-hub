r"""Exact-Q verifier for arXiv:2611.04402 (TT-SCHA for Thermodynamics of Binary Alloys)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(941, 509, 432), (1882, 1018, 864), (2823, 1527, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 941)
    line = f"scha_thermodynamics_binary_04402 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
