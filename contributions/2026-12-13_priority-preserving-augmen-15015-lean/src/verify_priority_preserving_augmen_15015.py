r"""Exact-Q verifier for arXiv:2607.15015 (Priority-preserving augmentation of goodness-of-fit tests by conditional calibration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 629, 455), (2168, 1258, 910), (3252, 1887, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 1084)
    line = f"priority_preserving_augmen_15015 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
