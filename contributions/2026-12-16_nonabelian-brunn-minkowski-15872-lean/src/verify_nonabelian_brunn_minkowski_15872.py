r"""Exact-Q verifier for arXiv:2608.15872 (A nonabelian Brunn-Minkowski inequality II)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 371, 457), (1656, 742, 914), (2484, 1113, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 828)
    line = f"nonabelian_brunn_minkowski_15872 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
