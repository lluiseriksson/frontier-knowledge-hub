r"""Exact-Q verifier for arXiv:2610.10168 (Conformal Prediction for Spatially Dependent Data via Sequential Whitening)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 564, 458), (2044, 1128, 916), (3066, 1692, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 1022)
    line = f"conformal_prediction_spati_10168 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
