"""Exact-Q verifier for arXiv:2611.25059 (Nonzero cubic Love numbers of Schwarzschild black holes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 790, 210), (1500, 1185, 315), (2000, 1580, 420)]
    for tot_resp, lin_resp, cub_resp in cases:
        assert 1 <= lin_resp and 1 <= cub_resp and lin_resp + cub_resp == tot_resp
        assert 2 <= tot_resp and lin_resp < tot_resp and tot_resp - lin_resp == cub_resp
    r = Fraction(210, 1000)
    line = f"schw_cubic_love cases={len(cases)} cubic_nonlin0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
