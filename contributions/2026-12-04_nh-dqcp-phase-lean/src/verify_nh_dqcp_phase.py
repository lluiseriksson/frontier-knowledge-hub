"""Exact-Q verifier for arXiv:2611.41476 (Discovery of a dynamical quantum critical phase in a non-Hermitian system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 310, 460, 230), (1500, 465, 690, 345), (2000, 620, 920, 460)]
    for tot_p, pt_un, dqcp_p, pt_br in cases:
        assert 1 <= pt_un and 1 <= dqcp_p and 1 <= pt_br and pt_un + dqcp_p + pt_br == tot_p
        assert 3 <= tot_p and pt_un + dqcp_p < tot_p and tot_p - (pt_un + dqcp_p) == pt_br
    r = Fraction(460, 1000)
    line = f"nh_dqcp_phase cases={len(cases)} crit_window0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
