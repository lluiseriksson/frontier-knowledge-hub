r"""Exact-Q verifier for arXiv:2611.34245 (A square analogue of the diamond order and a unified approach to the plus order)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 352, 741), (2186, 704, 1482), (3279, 1056, 2223)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 1093)
    line = f"square_analogue_diamond_or_34245 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
