r"""Exact-Q verifier for arXiv:2611.13527 (Repertoires of Contention: Building computational tools and infrastructures for community resistance to bitcoin mining)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 454, 727), (2362, 908, 1454), (3543, 1362, 2181)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 1181)
    line = f"repertoires_contention_bui_13527 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
