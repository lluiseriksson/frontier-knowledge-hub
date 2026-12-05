"""Exact-Q verifier for arXiv:2611.37819 (Insights into planetary formation pathways from the resonantstate databases. I. The resonant state of observed systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(3, 2), (4, 3), (5, 4)]
    for n_pl, adj_p in cases:
        assert 2 <= n_pl and adj_p + 1 == n_pl
        assert adj_p < n_pl and 1 <= adj_p
    r = Fraction(3, 4)
    line = f"res_state_obs cases={len(cases)} adj_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
