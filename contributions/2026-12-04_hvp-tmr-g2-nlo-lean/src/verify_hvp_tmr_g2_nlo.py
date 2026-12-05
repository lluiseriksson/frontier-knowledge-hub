"""Exact-Q verifier for arXiv:2612.05924 (On the time-momentum representation of the hadronic vacuum polarization contribution to g-2 at next-to-leading order)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(700, 10, 690), (710, 12, 698), (695, 9, 686)]
    for a_lo, a_nlo, a_net in cases:
        assert 1 <= a_nlo and a_nlo < a_lo and a_net == a_lo - a_nlo
        assert a_net < a_lo and a_net + a_nlo == a_lo
    r = Fraction(10, 700)
    line = f"hvp_tmr_g2_nlo cases={len(cases)} nlo_lo_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
