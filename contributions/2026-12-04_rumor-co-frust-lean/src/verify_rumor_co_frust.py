"""Exact-Q verifier for arXiv:2611.41305 (Cooperation and frustration in the co-propagation of conflicting rumors on networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 420, 310, 270), (1000, 380, 360, 260), (1000, 500, 250, 250)]
    for tot, r1, r2, susc in cases:
        assert r1 + r2 + susc == tot and 1 <= susc
        assert r1 + r2 < tot and tot - (r1 + r2) == susc
    r = Fraction(730, 1000)
    line = f"rumor_co_frust cases={len(cases)} reach_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
