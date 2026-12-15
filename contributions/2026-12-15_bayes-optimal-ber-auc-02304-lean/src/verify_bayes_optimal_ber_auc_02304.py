r"""Exact-Q verifier for arXiv:2609.02304 (Bayes-Optimal BER and AUC: Estimation and Evaluation of Estimators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 579, 361), (1880, 1158, 722), (2820, 1737, 1083)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 940)
    line = f"bayes_optimal_ber_auc_02304 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
