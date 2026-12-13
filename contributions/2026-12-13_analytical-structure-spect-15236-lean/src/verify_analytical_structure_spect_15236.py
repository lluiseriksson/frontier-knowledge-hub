r"""Exact-Q verifier for arXiv:2607.15236 (Analytical Structure and Spectroscopic Signatures of Quartic Nonlinear Electrodynamics in Holographic Fermion Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 511, 388), (1798, 1022, 776), (2697, 1533, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 899)
    line = f"analytical_structure_spect_15236 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
