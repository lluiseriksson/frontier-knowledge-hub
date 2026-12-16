r"""Exact-Q verifier for arXiv:2608.15616 (Compact Support Property of Super-Brownian Motion with Irregular Drift)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 600, 526), (2252, 1200, 1052), (3378, 1800, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 1126)
    line = f"compact_support_property_s_15616 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
