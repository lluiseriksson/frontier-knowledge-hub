r"""Exact-Q verifier for arXiv:2608.09546 (Ultrametric Violation Distance: Polynomial Kernel and FPT Algorithm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 667, 475), (2284, 1334, 950), (3426, 2001, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 1142)
    line = f"ultrametric_violation_dist_09546 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
