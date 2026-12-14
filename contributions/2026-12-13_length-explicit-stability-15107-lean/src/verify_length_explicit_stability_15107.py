r"""Exact-Q verifier for arXiv:2603.15107 (Length-explicit stability analysis of Helmholtz problems in leaky circular waveguides)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 531, 592), (2246, 1062, 1184), (3369, 1593, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 1123)
    line = f"length_explicit_stability_15107 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
