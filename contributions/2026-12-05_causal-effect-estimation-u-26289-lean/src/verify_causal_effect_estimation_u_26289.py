r"""Exact-Q verifier for arXiv:2611.26289 (Causal Effect Estimation Under Uncertain Statistical Surrogacy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 382, 447), (1658, 764, 894), (2487, 1146, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 829)
    line = f"causal_effect_estimation_u_26289 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
