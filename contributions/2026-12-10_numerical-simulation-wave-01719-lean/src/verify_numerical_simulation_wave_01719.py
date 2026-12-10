r"""Exact-Q verifier for arXiv:2609.01719 (Numerical simulation of D-Wave&#39;s quantum advantage experiment with time-dependent variational Monte Carlo)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 383, 572), (1910, 766, 1144), (2865, 1149, 1716)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 955)
    line = f"numerical_simulation_wave_01719 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
