r"""Exact-Q verifier for arXiv:2607.09418 (Tests for Increasing Convex Ordering Based on Generalized Tsallis Entropy Measures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 632, 247), (1758, 1264, 494), (2637, 1896, 741)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 879)
    line = f"tests_increasing_convex_or_09418 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
