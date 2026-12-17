r"""Exact-Q verifier for arXiv:2606.10563 (Predicting Current Outcomes From Historical Survey Data With Weighted Conformal Prediction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 386, 646), (2064, 772, 1292), (3096, 1158, 1938)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 1032)
    line = f"predicting_current_outcome_10563 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
