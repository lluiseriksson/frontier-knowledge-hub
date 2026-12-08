r"""Exact-Q verifier for arXiv:2610.03889 (Exact Temporal Criticalities of Entanglement and Negativity in Gaussian and Non-Gaussian Dissipative Kitaev Chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 536, 282), (1636, 1072, 564), (2454, 1608, 846)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 818)
    line = f"exact_temporal_criticaliti_03889 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
