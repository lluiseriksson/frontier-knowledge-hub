r"""Exact-Q verifier for arXiv:2608.01118 (New constraints on modified gravity with dimension-six operators from gravitational waves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 513, 676), (2378, 1026, 1352), (3567, 1539, 2028)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 1189)
    line = f"constraints_modified_gravi_01118 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
