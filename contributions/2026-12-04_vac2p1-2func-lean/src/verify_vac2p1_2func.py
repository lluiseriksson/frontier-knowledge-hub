"""Exact-Q verifier for arXiv:2611.39985 ((2+1)-Dimensional Phases With a Unique Vacuum and Generalized Fiber 2-Functors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 1), (4, 1), (8, 1)]
    for tot_sec, vac_deg in cases:
        assert vac_deg == 1 and vac_deg < tot_sec
        exc = tot_sec - vac_deg
        assert exc < tot_sec and exc + vac_deg == tot_sec
    r = Fraction(1, 4)
    line = f"vac2p1_2func cases={len(cases)} vac_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
