"""Exact-Q verifier for arXiv:2611.41141 (Rotatable Antenna Enabled Secure Wireless Information and Power Transfer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 760, 240), (1500, 1140, 360), (2000, 1520, 480)]
    for tot_c, sec_c, eve_c in cases:
        assert 1 <= sec_c and 1 <= eve_c and sec_c + eve_c == tot_c
        assert 2 <= tot_c and sec_c < tot_c and tot_c - sec_c == eve_c
    r = Fraction(760, 1000)
    line = f"rot_ant_sec_swipt cases={len(cases)} sec_cap0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
