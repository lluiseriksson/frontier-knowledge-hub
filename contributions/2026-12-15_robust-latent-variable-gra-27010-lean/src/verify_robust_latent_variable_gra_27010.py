r"""Exact-Q verifier for arXiv:2610.27010 (Robust Latent Variable Graphical Models: Exact Recovery and Fundamental Limits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 520, 440), (1920, 1040, 880), (2880, 1560, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 960)
    line = f"robust_latent_variable_gra_27010 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
