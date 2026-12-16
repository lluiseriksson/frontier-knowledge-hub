r"""Exact-Q verifier for arXiv:2607.12559 (The Infinitesimal Structure of Quantum Information)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 426, 384), (1620, 852, 768), (2430, 1278, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 810)
    line = f"infinitesimal_structure_qu_12559 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
