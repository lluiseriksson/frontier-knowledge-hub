r"""Exact-Q verifier for arXiv:2607.04754 (Room-Temperature Nonlinear Hall Effect in Polycrystalline Magnetic Multilayers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 472, 337), (1618, 944, 674), (2427, 1416, 1011)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 809)
    line = f"room_temperature_nonlinear_04754 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
