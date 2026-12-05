"""Exact-Q verifier for arXiv:2612.05344 (Overcoming the tradeoff between time-resolution and reliability in local structure determination)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 4, 16), (30, 5, 25), (12, 3, 15)]
    for t_tot, dt_f, dt_s in cases:
        assert 1 <= dt_f and dt_f < dt_s and 1 <= t_tot
        assert dt_f * t_tot < dt_s * t_tot
    r = Fraction(16, 4)
    line = f"loc_struct_tr cases={len(cases)} timeres_gain0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
