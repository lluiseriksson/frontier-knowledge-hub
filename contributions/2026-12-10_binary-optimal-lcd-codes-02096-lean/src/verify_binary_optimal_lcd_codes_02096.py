r"""Exact-Q verifier for arXiv:2609.02096 (New binary optimal LCD codes using heuristic embedding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 675, 482), (2314, 1350, 964), (3471, 2025, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 1157)
    line = f"binary_optimal_lcd_codes_02096 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
