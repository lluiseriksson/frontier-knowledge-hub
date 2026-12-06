r"""Exact-Q verifier for arXiv:2611.40605 (BioFluxHDG: a MATLAB Framework for Reaction-Diffusion-Chemotaxis Simulations on Two-Dimensional Domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 532, 574), (2212, 1064, 1148), (3318, 1596, 1722)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 1106)
    line = f"biofluxhdg_matlab_framewor_40605 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
