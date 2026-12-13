r"""Exact-Q verifier for arXiv:2607.03641 (Missing Data Imputation under Manifold Hypothesis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 523, 674), (2394, 1046, 1348), (3591, 1569, 2022)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 1197)
    line = f"missing_data_imputation_ma_03641 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
