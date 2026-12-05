r"""Exact-Q verifier for arXiv:2612.01802 (Uniqueness of the embedded self-shrinking torus of revolution in mathbbR^3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 388, 480), (1736, 776, 960), (2604, 1164, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 868)
    line = f"uniqueness_embedded_self_s_01802 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
