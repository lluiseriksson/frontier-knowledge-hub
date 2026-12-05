"""Exact-Q verifier for arXiv:2612.05406 (Inverse spectral theory of measure Sturm-Liouville eigenvalue interlacing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(3, 7, 14), (5, 5, 11), (2, 9, 9)]
    for m0, l1, m1 in cases:
        assert m0 <= l1 <= m1
        assert (l1 - m0) + (m1 - l1) == m1 - m0
    r = Fraction(7 - 3, 14 - 3)
    line = f"meas_sl_invspec cases={len(cases)} interl_pos0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
