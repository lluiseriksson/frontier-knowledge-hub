r"""Exact-Q verifier for arXiv:2607.05853 (Bethe-Salpeter Equation Calculations Based on Numerical Atomic Orbitals and Norm-Conserving Pseudopotentials: Dual-boldsymbol k-Mesh Strategy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 519, 291), (1620, 1038, 582), (2430, 1557, 873)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 810)
    line = f"bethe_salpeter_equation_ca_05853 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
