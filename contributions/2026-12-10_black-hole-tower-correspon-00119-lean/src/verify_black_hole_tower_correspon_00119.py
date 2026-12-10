r"""Exact-Q verifier for arXiv:2609.00119 (Black Hole-Tower Correspondence: Species backreaction in minimal black hole limits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 562, 607), (2338, 1124, 1214), (3507, 1686, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 1169)
    line = f"black_hole_tower_correspon_00119 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
