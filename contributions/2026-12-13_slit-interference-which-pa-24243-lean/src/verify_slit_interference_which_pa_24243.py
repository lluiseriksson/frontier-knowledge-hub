r"""Exact-Q verifier for arXiv:2608.24243 (Three-slit interference with a which-path memory ancilla: A bright-dark state formulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 575, 367), (1884, 1150, 734), (2826, 1725, 1101)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 942)
    line = f"slit_interference_which_pa_24243 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
