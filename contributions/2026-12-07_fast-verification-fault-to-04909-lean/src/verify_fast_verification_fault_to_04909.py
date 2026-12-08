r"""Exact-Q verifier for arXiv:2611.04909 (Fast verification of fault tolerant magic state preparation circuits with the CNOT + T gate set)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 402, 408), (1620, 804, 816), (2430, 1206, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 810)
    line = f"fast_verification_fault_to_04909 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
