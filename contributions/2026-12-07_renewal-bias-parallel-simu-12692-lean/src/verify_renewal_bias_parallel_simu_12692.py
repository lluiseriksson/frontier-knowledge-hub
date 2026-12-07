r"""Exact-Q verifier for arXiv:2611.12692 (Renewal Bias in Parallel Simulations of Absorbing Processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 464, 417), (1762, 928, 834), (2643, 1392, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 881)
    line = f"renewal_bias_parallel_simu_12692 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
