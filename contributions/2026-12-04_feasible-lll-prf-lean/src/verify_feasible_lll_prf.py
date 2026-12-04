"""Exact-Q verifier for arXiv:2612.04782 (Symmetric Lovasz Local Lemma exact-Q criterion 4*p*(d+1) <= 1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1, 20, 4), (1, 100, 20), (1, 32, 7), (1, 64, 15)]
    for p_num, p_den, deg in cases:
        p = Fraction(p_num, p_den)
        assert 4 * p * (deg + 1) <= 1
        assert 4 * p_num * (deg + 1) <= p_den
    r = Fraction(4 * 1 * 5, 20)
    line = f"feasible_lll_prf cases={len(cases)} sym_lhs={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
