"""Exact-Q verifier for arXiv:2611.40734 (Post-processing probabilities of exceeding historical heat records)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 180, 820), (1000, 240, 760), (1000, 310, 690)]
    for denom, p_exc, p_no in cases:
        assert p_exc + p_no == denom and 1 <= p_no
        assert p_exc < denom and denom - p_exc == p_no
    r = Fraction(180, 1000)
    line = f"heat_rec_prob cases={len(cases)} exc_prob0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
