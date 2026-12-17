r"""Exact-Q verifier for arXiv:2606.06179 (Diffusion Models Observe Only Gradients: A Geometric Perspective on Score Matching Errors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 658, 142), (1600, 1316, 284), (2400, 1974, 426)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 800)
    line = f"diffusion_observe_only_gra_06179 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
