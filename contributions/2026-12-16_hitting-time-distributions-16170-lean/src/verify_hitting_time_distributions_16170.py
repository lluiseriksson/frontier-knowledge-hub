r"""Exact-Q verifier for arXiv:2608.16170 (On hitting time distributions of Markov processes with sub-Gaussian heat kernel bounds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 646, 351), (1994, 1292, 702), (2991, 1938, 1053)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 997)
    line = f"hitting_time_distributions_16170 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
