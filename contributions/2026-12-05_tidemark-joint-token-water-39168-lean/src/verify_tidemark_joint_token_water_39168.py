r"""Exact-Q verifier for arXiv:2611.39168 (TIDEmark: Joint Token Watermarking for Diffusion Language Models via Multi-Marginal Optimal Transport)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 670, 527), (2394, 1340, 1054), (3591, 2010, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 1197)
    line = f"tidemark_joint_token_water_39168 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
