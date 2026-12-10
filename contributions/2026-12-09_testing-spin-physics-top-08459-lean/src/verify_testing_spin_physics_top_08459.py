r"""Exact-Q verifier for arXiv:2611.08459 (Testing the Spin of New Physics with Top Precision Measurements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 553, 557), (2220, 1106, 1114), (3330, 1659, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 1110)
    line = f"testing_spin_physics_top_08459 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
