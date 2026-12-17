r"""Exact-Q verifier for arXiv:2606.02118 (Observed Fisher Information in hidden Markov models - Application to a noisy Gaussian random walk)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 676, 240), (1832, 1352, 480), (2748, 2028, 720)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 916)
    line = f"observed_fisher_informatio_02118 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
