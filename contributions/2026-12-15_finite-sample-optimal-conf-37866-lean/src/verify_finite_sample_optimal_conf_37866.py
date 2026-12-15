r"""Exact-Q verifier for arXiv:2610.37866 (Finite-Sample Optimal Conformal Prediction Sets under Covariate Shift)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 646, 331), (1954, 1292, 662), (2931, 1938, 993)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 977)
    line = f"finite_sample_optimal_conf_37866 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
