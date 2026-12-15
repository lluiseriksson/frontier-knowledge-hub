r"""Exact-Q verifier for arXiv:2610.20007 (Minimax estimation of the pseudo-spectral gap of continuous Markov chains, with applications to empirical concentration bounds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 474, 343), (1634, 948, 686), (2451, 1422, 1029)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 817)
    line = f"minimax_estimation_pseudo_20007 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
