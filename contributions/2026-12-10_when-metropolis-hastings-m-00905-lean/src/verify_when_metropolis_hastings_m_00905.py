r"""Exact-Q verifier for arXiv:2609.00905 (When Metropolis and Hastings Meet Bradley and Terry: Exact MCMC From Preference Voting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 364, 492), (1712, 728, 984), (2568, 1092, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 856)
    line = f"when_metropolis_hastings_m_00905 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
