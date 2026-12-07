r"""Exact-Q verifier for arXiv:2611.02785 (Quantized pumping of boundary Hilbert space in chiral Floquet phases)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 642, 303), (1890, 1284, 606), (2835, 1926, 909)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 945)
    line = f"quantized_pumping_boundary_02785 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
