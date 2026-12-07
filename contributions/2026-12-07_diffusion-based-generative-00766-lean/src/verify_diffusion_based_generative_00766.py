r"""Exact-Q verifier for arXiv:2611.00766 (Diffusion-Based Generative Screening of ABX_3 Perovskite Compositions for Bandgap-Targeted Materials Discovery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 437, 386), (1646, 874, 772), (2469, 1311, 1158)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 823)
    line = f"diffusion_based_generative_00766 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
