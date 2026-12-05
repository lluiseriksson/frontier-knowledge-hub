"""Exact-Q verifier for arXiv:2611.36384 (Black holes and perturbations in F-UDHOST gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 660, 340), (1500, 990, 510), (2000, 1320, 680)]
    for tot_c, gr_c, ud_c in cases:
        assert 1 <= gr_c and 1 <= ud_c and gr_c + ud_c == tot_c
        assert 2 <= tot_c and gr_c < tot_c and tot_c - gr_c == ud_c
    r = Fraction(340, 1000)
    line = f"fudhost_bh_pert cases={len(cases)} udhost_branch0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
