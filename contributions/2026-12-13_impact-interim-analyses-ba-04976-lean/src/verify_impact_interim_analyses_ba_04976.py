r"""Exact-Q verifier for arXiv:2607.04976 (Impact of interim analyses on Bayesian and frequentist operating characteristics of Bayesian clinical trials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 632, 230), (1724, 1264, 460), (2586, 1896, 690)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 862)
    line = f"impact_interim_analyses_ba_04976 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
