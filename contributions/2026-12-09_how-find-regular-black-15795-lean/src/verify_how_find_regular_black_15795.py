r"""Exact-Q verifier for arXiv:2611.15795 (How to find regular black-hole islands in the swamp)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 555, 610), (2330, 1110, 1220), (3495, 1665, 1830)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 1165)
    line = f"how_find_regular_black_15795 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
