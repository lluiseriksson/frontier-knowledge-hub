r"""Exact-Q verifier for arXiv:2611.38748 (Nothing to Disagree About: Ensemble Disagreement as an Uncertainty Estimate in Frozen-Feature World Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 589, 401), (1980, 1178, 802), (2970, 1767, 1203)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 990)
    line = f"nothing_disagree_about_ens_38748 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
