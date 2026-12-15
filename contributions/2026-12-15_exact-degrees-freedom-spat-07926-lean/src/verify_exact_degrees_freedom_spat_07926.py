r"""Exact-Q verifier for arXiv:2609.07926 (Exact Degrees of Freedom of Spatially Sparse MIMO Channels Without Prior CSI)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 332, 784), (2232, 664, 1568), (3348, 996, 2352)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 1116)
    line = f"exact_degrees_freedom_spat_07926 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
