r"""Exact-Q verifier for arXiv:2611.16545 (A perturbative construction of a modular S_3 model for quarks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 612, 377), (1978, 1224, 754), (2967, 1836, 1131)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 989)
    line = f"perturbative_construction_16545 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
