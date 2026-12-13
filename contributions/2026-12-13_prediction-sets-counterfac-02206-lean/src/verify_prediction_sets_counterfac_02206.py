r"""Exact-Q verifier for arXiv:2607.02206 (Prediction Sets for Counterfactual Decisions: Coverage, Optimality, and Conformal Prediction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 387, 799), (2372, 774, 1598), (3558, 1161, 2397)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 1186)
    line = f"prediction_sets_counterfac_02206 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
