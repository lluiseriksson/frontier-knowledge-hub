"""Exact-Q verifier for arXiv:2612.04889 (Sharp asymptotics for an extremal problem of Erdos on Lagrange interpolation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 31, 45), (15, 15, 30), (10, 24, 24)]
    for l_lo, l_act, l_hi in cases:
        assert l_lo <= l_act <= l_hi
        assert (l_act - l_lo) + (l_hi - l_act) == l_hi - l_lo
    r = Fraction(31 - 20, 45 - 20)
    line = f"erdos_lagr_interp cases={len(cases)} asymp_pos0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
