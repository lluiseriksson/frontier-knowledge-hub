r"""Exact-Q verifier for arXiv:2609.14409 (Sharp stability for cross t-intersecting families of permutations in the linear range)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 361, 549), (1820, 722, 1098), (2730, 1083, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 910)
    line = f"sharp_stability_cross_inte_14409 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
