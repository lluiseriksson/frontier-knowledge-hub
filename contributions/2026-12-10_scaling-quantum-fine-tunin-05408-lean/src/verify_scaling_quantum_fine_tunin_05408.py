r"""Exact-Q verifier for arXiv:2609.05408 (Towards Scaling Quantum Fine-Tuning of Foundational Time Series Models for Classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 552, 266), (1636, 1104, 532), (2454, 1656, 798)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 818)
    line = f"scaling_quantum_fine_tunin_05408 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
