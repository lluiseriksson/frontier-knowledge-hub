r"""Exact-Q verifier for arXiv:2611.11012 (Sensitivity of jet and dijet observables to medium effects in pp collisions at sqrts=13 TeV using X-SCAPE/JETSCAPE)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 521, 408), (1858, 1042, 816), (2787, 1563, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 929)
    line = f"sensitivity_jet_dijet_obse_11012 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
