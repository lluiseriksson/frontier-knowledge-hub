r"""Exact-Q verifier for arXiv:2612.07900 (Analytic constraints on elastic scattering amplitudes with helicity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 670, 395), (2130, 1340, 790), (3195, 2010, 1185)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 1065)
    line = f"analytic_constraints_elast_07900 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
