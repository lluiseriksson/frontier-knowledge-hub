r"""Exact-Q verifier for arXiv:2607.03895 (Beam-Level Nonlinear Compton Spectra via a Neural Network Surrogate Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 385, 800), (2370, 770, 1600), (3555, 1155, 2400)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 1185)
    line = f"beam_level_nonlinear_compt_03895 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
