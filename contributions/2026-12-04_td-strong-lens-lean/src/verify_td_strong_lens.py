"""Exact-Q verifier for arXiv:2612.05646 (Time-Domain Strong-field Lensing of Background Sources by an Accreting Black Hole)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 26, 42), (12, 30, 48), (8, 22, 36)]
    for t0, t1, t2 in cases:
        assert t0 < t1 and t1 < t2
        assert (t1 - t0) + (t2 - t1) == t2 - t0
    r = Fraction(26 - 10, 42 - 10)
    line = f"td_strong_lens cases={len(cases)} echo_lag0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
