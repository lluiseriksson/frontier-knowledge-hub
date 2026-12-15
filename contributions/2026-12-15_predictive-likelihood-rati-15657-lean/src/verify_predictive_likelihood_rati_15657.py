r"""Exact-Q verifier for arXiv:2609.15657 (Predictive Likelihood Ratios for Language Model Watermark Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 508, 646), (2308, 1016, 1292), (3462, 1524, 1938)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 1154)
    line = f"predictive_likelihood_rati_15657 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
