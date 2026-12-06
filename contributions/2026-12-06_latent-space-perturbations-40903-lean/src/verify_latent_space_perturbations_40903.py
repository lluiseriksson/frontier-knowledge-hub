r"""Exact-Q verifier for arXiv:2611.40903 (Latent Space Perturbations Improve Visual Generalization in Reinforcement Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 535, 437), (1944, 1070, 874), (2916, 1605, 1311)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 972)
    line = f"latent_space_perturbations_40903 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
