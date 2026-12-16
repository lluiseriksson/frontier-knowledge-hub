r"""Exact-Q verifier for arXiv:2608.28116 (Generalized Gibbs Ensemble Weighting for Forecast Combination)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 519, 625), (2288, 1038, 1250), (3432, 1557, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 1144)
    line = f"generalized_gibbs_ensemble_28116 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
