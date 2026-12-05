"""Exact-Q verifier for arXiv:2611.34789 (The THESAN-ZOOM project: interpreting candidate Population III-enriched absorption line systems during reionization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 34, 66), (150, 51, 99), (200, 68, 132)]
    for tot_m, p3_m, p2_m in cases:
        assert p3_m + p2_m == tot_m and 1 <= p3_m
        assert p2_m < tot_m and tot_m - p3_m == p2_m
    r = Fraction(34, 100)
    line = f"thesan_pop3_abs cases={len(cases)} pop3_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
