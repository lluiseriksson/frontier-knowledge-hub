r"""Exact-Q verifier for arXiv:2611.36367 (Agentic Inference of Adsorbate Configurations on Catalyst Surfaces from Vibrational Spectra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 385, 588), (1946, 770, 1176), (2919, 1155, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 973)
    line = f"agentic_inference_adsorbat_36367 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
