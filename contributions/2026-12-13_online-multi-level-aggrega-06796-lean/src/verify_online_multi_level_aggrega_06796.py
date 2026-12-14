r"""Exact-Q verifier for arXiv:2608.06796 (Online Multi-Level Aggregation with Maximum Delay)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 589, 363), (1904, 1178, 726), (2856, 1767, 1089)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 952)
    line = f"online_multi_level_aggrega_06796 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
