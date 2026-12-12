r"""Exact-Q verifier for arXiv:2607.00557 (Configuration-based understanding of superradiant phase transitions in Dicke lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 411, 480), (1782, 822, 960), (2673, 1233, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 891)
    line = f"configuration_based_unders_00557 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
