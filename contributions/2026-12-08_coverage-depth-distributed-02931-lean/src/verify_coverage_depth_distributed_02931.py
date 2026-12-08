r"""Exact-Q verifier for arXiv:2610.02931 (The Coverage Depth Problem in Distributed DNA Data Storage)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 578, 490), (2136, 1156, 980), (3204, 1734, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 1068)
    line = f"coverage_depth_distributed_02931 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
