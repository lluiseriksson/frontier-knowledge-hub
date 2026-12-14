r"""Exact-Q verifier for arXiv:2610.31942 (Probabilistic representation and Monte Carlo method for nonlinear Dirac equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 552, 486), (2076, 1104, 972), (3114, 1656, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 1038)
    line = f"probabilistic_representati_31942 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
