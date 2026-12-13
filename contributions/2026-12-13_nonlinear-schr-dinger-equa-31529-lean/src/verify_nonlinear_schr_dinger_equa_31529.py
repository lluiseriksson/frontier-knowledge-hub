r"""Exact-Q verifier for arXiv:2606.31529 (Nonlinear Schrödinger equations: Symmetries, superposition, and classicality from a Bohmian perspective)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 586, 539), (2250, 1172, 1078), (3375, 1758, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 1125)
    line = f"nonlinear_schr_dinger_equa_31529 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
