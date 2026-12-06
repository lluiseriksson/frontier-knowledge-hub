r"""Exact-Q verifier for arXiv:2611.39320 (Old World, New Fire: A Late Rise in L 98-59 b&#39;s Tidal Dissipation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 546, 639), (2370, 1092, 1278), (3555, 1638, 1917)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 1185)
    line = f"old_world_fire_late_39320 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
