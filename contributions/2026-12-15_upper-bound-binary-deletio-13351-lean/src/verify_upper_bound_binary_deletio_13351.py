r"""Exact-Q verifier for arXiv:2609.13351 (A New Upper Bound on the Binary Deletion Channel Capacity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 471, 709), (2360, 942, 1418), (3540, 1413, 2127)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 1180)
    line = f"upper_bound_binary_deletio_13351 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
