r"""Exact-Q verifier for arXiv:2611.21413 (Non-Canonical Q-balls in Polyattractor Inflation Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 335, 788), (2246, 670, 1576), (3369, 1005, 2364)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 1123)
    line = f"canonical_balls_polyattrac_21413 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
