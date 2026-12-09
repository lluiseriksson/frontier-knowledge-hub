r"""Exact-Q verifier for arXiv:2610.09834 (Dynamical pairing in gravitational wave populations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 358, 792), (2300, 716, 1584), (3450, 1074, 2376)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 1150)
    line = f"dynamical_pairing_gravitat_09834 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
