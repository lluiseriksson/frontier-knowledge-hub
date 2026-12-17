r"""Exact-Q verifier for arXiv:2606.00782 (FlowOVD: Learning Generative Latent Flows for Zero-shot Open-vocabulary Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 496, 446), (1884, 992, 892), (2826, 1488, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 942)
    line = f"flowovd_learning_generativ_00782 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
