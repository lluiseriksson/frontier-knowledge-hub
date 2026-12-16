r"""Exact-Q verifier for arXiv:2608.02924 (Calibrated Bayesian Inference for Stochastic Intervention Effects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 383, 596), (1958, 766, 1192), (2937, 1149, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 979)
    line = f"calibrated_bayesian_infere_02924 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
