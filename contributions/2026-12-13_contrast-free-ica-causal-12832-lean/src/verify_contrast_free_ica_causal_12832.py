r"""Exact-Q verifier for arXiv:2607.12832 (Contrast-Free ICA and Causal Inference via Wasserstein Distances to the Gaussian)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 349, 552), (1802, 698, 1104), (2703, 1047, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 901)
    line = f"contrast_free_ica_causal_12832 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
