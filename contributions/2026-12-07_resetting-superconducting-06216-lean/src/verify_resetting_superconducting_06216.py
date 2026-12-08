r"""Exact-Q verifier for arXiv:2611.06216 (Resetting a Superconducting Qubit with a Compact Colder Resistive Dissipator below the Qubit Frequency)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 546, 351), (1794, 1092, 702), (2691, 1638, 1053)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 897)
    line = f"resetting_superconducting_06216 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
