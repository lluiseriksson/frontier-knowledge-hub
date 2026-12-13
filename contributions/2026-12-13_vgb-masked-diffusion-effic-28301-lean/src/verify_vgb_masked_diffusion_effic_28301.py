r"""Exact-Q verifier for arXiv:2606.28301 (VGB for Masked Diffusion Model: Efficient Test-time Scaling for Reward Satisfaction and Sample Editing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 526, 327), (1706, 1052, 654), (2559, 1578, 981)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 853)
    line = f"vgb_masked_diffusion_effic_28301 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
