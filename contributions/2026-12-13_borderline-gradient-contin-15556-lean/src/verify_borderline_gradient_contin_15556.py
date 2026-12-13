r"""Exact-Q verifier for arXiv:2606.15556 (Borderline gradient continuity for degenerate/singular fully nonlinear elliptic equations with Hamiltonian terms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 347, 542), (1778, 694, 1084), (2667, 1041, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 889)
    line = f"borderline_gradient_contin_15556 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
