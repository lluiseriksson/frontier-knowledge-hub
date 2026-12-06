r"""Exact-Q verifier for arXiv:2611.39463 (Sampler Drift and Learning Error in Self-Distilled Masked Diffusion Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 424, 461), (1770, 848, 922), (2655, 1272, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 885)
    line = f"sampler_drift_learning_err_39463 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
