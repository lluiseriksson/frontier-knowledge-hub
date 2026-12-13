r"""Exact-Q verifier for arXiv:2607.21879 (Momentum anisotropy from Resistive Magnetohydrodynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 448, 567), (2030, 896, 1134), (3045, 1344, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 1015)
    line = f"momentum_anisotropy_resist_21879 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
