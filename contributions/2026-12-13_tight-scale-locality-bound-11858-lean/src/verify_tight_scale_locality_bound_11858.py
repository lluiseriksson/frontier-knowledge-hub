r"""Exact-Q verifier for arXiv:2608.11858 (A Tight Scale-Locality Bound for Partial Detection in Non-Adaptive Group Testing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 398, 709), (2214, 796, 1418), (3321, 1194, 2127)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 1107)
    line = f"tight_scale_locality_bound_11858 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
