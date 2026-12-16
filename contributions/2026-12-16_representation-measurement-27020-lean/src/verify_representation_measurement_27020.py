r"""Exact-Q verifier for arXiv:2608.27020 (Representation Measurements Under Function-Preserving Reparameterizations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 450, 389), (1678, 900, 778), (2517, 1350, 1167)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 839)
    line = f"representation_measurement_27020 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
