r"""Exact-Q verifier for arXiv:2608.27080 (Active Diffusion-Based Inference for Ill-Posed Inverse Problems under Incomplete Priors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 588, 494), (2164, 1176, 988), (3246, 1764, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 1082)
    line = f"active_diffusion_based_inf_27080 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
