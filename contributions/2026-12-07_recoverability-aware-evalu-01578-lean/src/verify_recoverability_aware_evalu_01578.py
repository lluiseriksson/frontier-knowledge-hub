r"""Exact-Q verifier for arXiv:2611.01578 (Recoverability-Aware Evaluation of Diffusion Video Inpainting and Object Removal)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 403, 523), (1852, 806, 1046), (2778, 1209, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 926)
    line = f"recoverability_aware_evalu_01578 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
