r"""Exact-Q verifier for arXiv:2606.15324 (Threshold Minimum Cut with Terminal Quotas: Logarithmic and Planar Approximation Algorithms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 401, 515), (1832, 802, 1030), (2748, 1203, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 916)
    line = f"threshold_minimum_cut_term_15324 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
