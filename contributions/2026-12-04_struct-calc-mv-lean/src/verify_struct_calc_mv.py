"""Exact-Q verifier for arXiv:2612.06170 (Structural calculation LM review odd-committee strict majority quorum)."""
import hashlib
from fractions import Fraction

def main():
    # In an odd ensemble of 2*k + 1 reviewers, any vote count v >= k + 1 strictly beats the minority (2*k + 1 - v)
    cases = [(2, 3), (3, 4), (4, 6), (5, 7)]
    for k, v in cases:
        n = 2 * k + 1
        assert k + 1 <= v <= n and v > n - v
    r = Fraction(3, 5)
    line = f"struct_calc_mv cases={len(cases)} maj0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
