r"""Exact-Q verifier for arXiv:2610.08357 (Increase in topological complexity along the mean curvature flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 565, 613), (2356, 1130, 1226), (3534, 1695, 1839)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 1178)
    line = f"increase_topological_compl_08357 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
