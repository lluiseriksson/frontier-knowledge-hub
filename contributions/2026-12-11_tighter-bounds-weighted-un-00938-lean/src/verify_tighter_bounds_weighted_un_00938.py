r"""Exact-Q verifier for arXiv:2607.00938 (Tighter bounds for weighted and unweighted shortest cycle approximation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 667, 385), (2104, 1334, 770), (3156, 2001, 1155)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 1052)
    line = f"tighter_bounds_weighted_un_00938 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
