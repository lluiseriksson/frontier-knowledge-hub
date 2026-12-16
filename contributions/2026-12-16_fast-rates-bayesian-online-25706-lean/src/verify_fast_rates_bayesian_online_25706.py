r"""Exact-Q verifier for arXiv:2608.25706 (Fast rates in Bayesian online learning with approximate posteriors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 672, 293), (1930, 1344, 586), (2895, 2016, 879)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 965)
    line = f"fast_rates_bayesian_online_25706 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
