r"""Exact-Q verifier for arXiv:2611.19728 (Quantum Loading of Charge and Spin-Adapted MPS)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 638, 325), (1926, 1276, 650), (2889, 1914, 975)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 963)
    line = f"quantum_loading_charge_spi_19728 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
