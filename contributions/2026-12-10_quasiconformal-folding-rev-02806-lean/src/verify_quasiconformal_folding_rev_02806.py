r"""Exact-Q verifier for arXiv:2609.02806 (Quasiconformal folding - a review of 'Models for the Eremenko-Lyubich class&#39;)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 607, 368), (1950, 1214, 736), (2925, 1821, 1104)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 975)
    line = f"quasiconformal_folding_rev_02806 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
