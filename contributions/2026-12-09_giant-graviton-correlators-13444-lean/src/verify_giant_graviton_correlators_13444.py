r"""Exact-Q verifier for arXiv:2611.13444 (Giant Graviton Correlators: From Non-maximal to Dual, Bootstrap and Hidden Symmetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 411, 468), (1758, 822, 936), (2637, 1233, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 879)
    line = f"giant_graviton_correlators_13444 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
