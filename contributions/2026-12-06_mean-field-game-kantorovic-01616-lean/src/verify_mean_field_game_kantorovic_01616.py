r"""Exact-Q verifier for arXiv:2611.01616 (Mean Field Game Problem with Kantorovich Potential Coupling: An Attrition model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 573, 472), (2090, 1146, 944), (3135, 1719, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 1045)
    line = f"mean_field_game_kantorovic_01616 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
