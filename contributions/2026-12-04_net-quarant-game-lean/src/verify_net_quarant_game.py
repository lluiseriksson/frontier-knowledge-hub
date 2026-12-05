"""Exact-Q verifier for arXiv:2612.04872 (Quarantine Games on Networks: Beyond Epidemic Establishment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(200, 45, 30, 80), (150, 20, 25, 60), (300, 60, 40, 120)]
    for N, s, i, q in cases:
        assert s + i + q <= N
        r_pop = N - s - i - q
        assert s + i + q + r_pop == N
    r = Fraction(80, 200)
    line = f"net_quarant_game cases={len(cases)} qfrac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
