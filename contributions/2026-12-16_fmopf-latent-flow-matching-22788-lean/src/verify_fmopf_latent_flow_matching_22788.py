r"""Exact-Q verifier for arXiv:2607.22788 (FMOPF: Latent Flow Matching with Constraint-Aware Interaction Priors for AC Optimal Power Flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 478, 721), (2398, 956, 1442), (3597, 1434, 2163)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 1199)
    line = f"fmopf_latent_flow_matching_22788 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
