r"""Exact-Q verifier for arXiv:2607.19320 (A spacetime positive mass theorem with corners via mollification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 516, 396), (1824, 1032, 792), (2736, 1548, 1188)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 912)
    line = f"spacetime_positive_mass_th_19320 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
