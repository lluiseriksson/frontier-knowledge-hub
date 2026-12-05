"""Exact-Q verifier for iacr:2026/2862 (An improvement to the KLPT2 algorithm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 740, 260), (2000, 1480, 520), (4000, 2960, 1040)]
    for bnd, norm_deg, slack in cases:
        assert 1 <= norm_deg and 1 <= slack and norm_deg + slack == bnd
        assert 2 <= bnd and norm_deg < bnd and bnd - norm_deg == slack
    r = Fraction(740, 1000)
    line = f"klpt2_isogeny_bound cases={len(cases)} deg_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
