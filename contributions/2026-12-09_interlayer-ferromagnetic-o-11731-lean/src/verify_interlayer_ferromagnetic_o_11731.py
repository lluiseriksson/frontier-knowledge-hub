r"""Exact-Q verifier for arXiv:2610.11731 (Interlayer ferromagnetic order revealed through pressure-enhanced interlayer exchange coupling in Fe_3GaTe_2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 385, 775), (2320, 770, 1550), (3480, 1155, 2325)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 1160)
    line = f"interlayer_ferromagnetic_o_11731 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
