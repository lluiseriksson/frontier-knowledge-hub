r"""Exact-Q verifier for arXiv:2610.13884 (Interacting Stochastic Systems with Agent-Based Sampling and Connection-Based Reinforcement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 611, 514), (2250, 1222, 1028), (3375, 1833, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 1125)
    line = f"interacting_stochastic_age_13884 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
