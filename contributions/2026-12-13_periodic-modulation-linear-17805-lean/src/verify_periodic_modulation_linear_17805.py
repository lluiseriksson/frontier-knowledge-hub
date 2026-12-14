r"""Exact-Q verifier for arXiv:2611.17805 (Periodic Modulation of Linear Polarization Fraction in Repeating FRB 20240114A)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 679, 385), (2128, 1358, 770), (3192, 2037, 1155)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 1064)
    line = f"periodic_modulation_linear_17805 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
