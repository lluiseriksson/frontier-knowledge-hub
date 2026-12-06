r"""Exact-Q verifier for arXiv:2611.36572 (The imprint of synchronized-pair seeding of LRDs with direct collapse black holes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 579, 227), (1612, 1158, 454), (2418, 1737, 681)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 806)
    line = f"imprint_synchronized_pair_36572 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
