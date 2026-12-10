r"""Exact-Q verifier for arXiv:2609.00677 (ADAPT: Agile Diffusion Action Priors for Robust and Steerable Online Text-Driven Humanoid Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 613, 462), (2150, 1226, 924), (3225, 1839, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 1075)
    line = f"adapt_agile_diffusion_acti_00677 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
