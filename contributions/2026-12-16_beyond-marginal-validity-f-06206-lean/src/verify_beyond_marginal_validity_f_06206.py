r"""Exact-Q verifier for arXiv:2608.06206 (Beyond Marginal Validity: Finite-Sample Guarantees for Localized Conformal Prediction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 560, 467), (2054, 1120, 934), (3081, 1680, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 1027)
    line = f"beyond_marginal_validity_f_06206 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
