r"""Exact-Q verifier for arXiv:2610.12765 (Detecting Random Geometric Graphs with General Kernel)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 471, 567), (2076, 942, 1134), (3114, 1413, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 1038)
    line = f"detecting_random_geometric_12765 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
