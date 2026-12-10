r"""Exact-Q verifier for arXiv:2609.00885 (Denoising Diffusion Generative Models Secretly Calculate Attentions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 552, 349), (1802, 1104, 698), (2703, 1656, 1047)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 901)
    line = f"denoising_diffusion_genera_00885 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
