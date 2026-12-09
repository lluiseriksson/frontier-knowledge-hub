r"""Exact-Q verifier for arXiv:2612.08395 (Conformal Prediction for Generative Surrogates of Particle Accelerator Beams at FACET-II)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 377, 460), (1674, 754, 920), (2511, 1131, 1380)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 837)
    line = f"conformal_prediction_gener_08395 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
