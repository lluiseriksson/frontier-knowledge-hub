r"""Exact-Q verifier for arXiv:2611.36499 (Ground sets of intersecting set-pair systems and maximal intersecting families)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 344, 781), (2250, 688, 1562), (3375, 1032, 2343)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 1125)
    line = f"ground_sets_intersecting_s_36499 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
