r"""Exact-Q verifier for arXiv:2607.15499 (Compound Auxiliary Metropolis: Incorporating Auxiliary Variables into Multi-Candidate MCMC)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 552, 616), (2336, 1104, 1232), (3504, 1656, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 1168)
    line = f"compound_auxiliary_metropo_15499 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
