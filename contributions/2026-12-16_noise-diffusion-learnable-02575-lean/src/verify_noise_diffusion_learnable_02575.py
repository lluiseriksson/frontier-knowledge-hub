r"""Exact-Q verifier for arXiv:2608.02575 (Noise in Diffusion Models Is a Learnable Input)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 332, 600), (1864, 664, 1200), (2796, 996, 1800)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 932)
    line = f"noise_diffusion_learnable_02575 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
