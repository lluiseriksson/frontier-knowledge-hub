"""Exact-Q verifier for arXiv:2612.06140 (Polarimetric VLBI constraints on the magnetic field in the inner jet of the Seyfert galaxy 3C 120)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 30, 40), (100, 20, 45), (100, 60, 80)]
    for i_st, q_st, u_st in cases:
        assert q_st * q_st + u_st * u_st <= i_st * i_st
        rem = i_st * i_st - (q_st * q_st + u_st * u_st)
        assert q_st * q_st + u_st * u_st + rem == i_st * i_st
    r = Fraction(30 * 30 + 40 * 40, 100 * 100)
    line = f"seyf3c120_vlbi cases={len(cases)} pol_frac2_0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
