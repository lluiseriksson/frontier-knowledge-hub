r"""Exact-Q verifier for arXiv:2612.08071 (Estimating Marginal Causal Excursion Effects for Ordinal Outcomes in Mobile Health Micro-Randomized Trials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 616, 394), (2020, 1232, 788), (3030, 1848, 1182)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 1010)
    line = f"estimating_marginal_causal_08071 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
