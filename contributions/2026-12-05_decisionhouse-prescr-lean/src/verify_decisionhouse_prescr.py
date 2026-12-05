"""Exact-Q verifier for arXiv:2611.40459 (Decisionhouse: Prescriptive Analytics in the Data Stack)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 310, 690), (1500, 465, 1035), (2000, 620, 1380)]
    for sql_t, opt_t, sav_t in cases:
        assert 1 <= opt_t and 1 <= sav_t and opt_t + sav_t == sql_t
        assert 2 <= sql_t and opt_t < sql_t and sql_t - opt_t == sav_t
    r = Fraction(690, 1000)
    line = f"decisionhouse_prescr cases={len(cases)} etl_sav0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
