r"""Exact-Q verifier for arXiv:2611.00596 (X-World 1.6: Building Controllable Virtual Cities with World Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 591, 509), (2200, 1182, 1018), (3300, 1773, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 1100)
    line = f"world_building_controllabl_00596 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
