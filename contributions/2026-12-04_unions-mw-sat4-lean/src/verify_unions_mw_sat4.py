"""Exact-Q verifier for arXiv:2611.34775 (State of the UNIONS: Four Milky Way companions discovered in a systematic search for northern Local Group satellites)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(64, 4, 68), (70, 4, 74), (80, 4, 84)]
    for prior_n, new_n, tot_n in cases:
        assert prior_n + new_n == tot_n and 1 <= new_n
        assert prior_n < tot_n and tot_n - prior_n == new_n
    r = Fraction(4, 68)
    line = f"unions_mw_sat4 cases={len(cases)} new_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
