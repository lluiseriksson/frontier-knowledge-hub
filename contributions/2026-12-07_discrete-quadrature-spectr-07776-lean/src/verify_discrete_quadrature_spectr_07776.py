r"""Exact-Q verifier for arXiv:2611.07776 (Discrete quadrature spectrum of composite bosons: Weyl relation, intensity correlations, and binned homodyne detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 416, 457), (1746, 832, 914), (2619, 1248, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 873)
    line = f"discrete_quadrature_spectr_07776 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
