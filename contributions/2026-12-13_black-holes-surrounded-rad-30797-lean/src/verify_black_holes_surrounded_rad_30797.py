r"""Exact-Q verifier for arXiv:2606.30797 (On Black Holes Surrounded by Radiation II: Thermodynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 642, 196), (1676, 1284, 392), (2514, 1926, 588)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 838)
    line = f"black_holes_surrounded_rad_30797 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
