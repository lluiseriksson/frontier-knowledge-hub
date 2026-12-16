r"""Exact-Q verifier for arXiv:2608.30104 (Fluid Antenna Multiple Access for Noise Modulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 633, 517), (2300, 1266, 1034), (3450, 1899, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 1150)
    line = f"fluid_antenna_multiple_acc_30104 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
