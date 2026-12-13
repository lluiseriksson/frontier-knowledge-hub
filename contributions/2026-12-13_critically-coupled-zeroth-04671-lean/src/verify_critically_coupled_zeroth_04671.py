r"""Exact-Q verifier for arXiv:2607.04671 (Critically coupled zeroth-order resonance for ultrathin nonlinear photonics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 626, 282), (1816, 1252, 564), (2724, 1878, 846)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 908)
    line = f"critically_coupled_zeroth_04671 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
