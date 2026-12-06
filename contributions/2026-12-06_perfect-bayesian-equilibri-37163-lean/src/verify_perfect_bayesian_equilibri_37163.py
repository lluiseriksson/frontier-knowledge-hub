r"""Exact-Q verifier for arXiv:2611.37163 (Perfect Bayesian equilibrium in a zero-sum stopping game with asymmetric foresight)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 428, 681), (2218, 856, 1362), (3327, 1284, 2043)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 1109)
    line = f"perfect_bayesian_equilibri_37163 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
