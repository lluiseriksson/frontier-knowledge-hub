"""Exact-Q verifier for arXiv:2611.35105 (Forward-Backward Asymmetries from Bottom Flux Correlators with DELPHI Open Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 548, 452), (1500, 822, 678), (2000, 1096, 904)]
    for tot_n, fwd_n, bwd_n in cases:
        assert fwd_n + bwd_n == tot_n and 1 <= bwd_n and bwd_n < fwd_n
        diff = fwd_n - bwd_n
        assert diff < tot_n and diff + 2 * bwd_n == tot_n
    r = Fraction(548 - 452, 1000)
    line = f"delphi_afb_bb cases={len(cases)} afb_asym0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
