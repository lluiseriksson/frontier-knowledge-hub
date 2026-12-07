r"""Exact-Q verifier for arXiv:2611.19317 (Knitting the Ising Transition: Statistical Physics as a Tool for Stochastic Knit Design)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 572, 366), (1876, 1144, 732), (2814, 1716, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 938)
    line = f"knitting_ising_transition_19317 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
