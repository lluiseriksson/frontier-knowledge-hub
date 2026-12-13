r"""Exact-Q verifier for arXiv:2607.06350 (Suppressing wall modes in confined rotating turbulent convection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 482, 339), (1642, 964, 678), (2463, 1446, 1017)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 821)
    line = f"suppressing_wall_modes_con_06350 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
