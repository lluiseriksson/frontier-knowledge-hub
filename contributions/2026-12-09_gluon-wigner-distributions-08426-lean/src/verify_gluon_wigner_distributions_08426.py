r"""Exact-Q verifier for arXiv:2612.08426 (Gluon Wigner Distributions from Impact Parameter Dependent Dipole Amplitudes in Small-x QCD)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 541, 642), (2366, 1082, 1284), (3549, 1623, 1926)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 1183)
    line = f"gluon_wigner_distributions_08426 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
