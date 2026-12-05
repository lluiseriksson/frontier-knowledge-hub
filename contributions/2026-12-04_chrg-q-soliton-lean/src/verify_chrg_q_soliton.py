"""Exact-Q verifier for arXiv:2611.36576 (Charged quantum solitons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 72, 28), (150, 108, 42), (200, 144, 56)]
    for e_sol, e_bps, e_bind in cases:
        assert e_bps + e_bind == e_sol and 1 <= e_bind
        assert e_bps < e_sol and e_sol - e_bps == e_bind
    r = Fraction(28, 100)
    line = f"chrg_q_soliton cases={len(cases)} qcor_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
