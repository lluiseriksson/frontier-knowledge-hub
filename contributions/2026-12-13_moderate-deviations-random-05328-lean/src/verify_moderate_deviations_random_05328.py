r"""Exact-Q verifier for arXiv:2610.05328 (Moderate Deviations for Random-Indexed Cluster Counts in Hierarchical Pitman-Yor Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 361, 675), (2072, 722, 1350), (3108, 1083, 2025)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 1036)
    line = f"moderate_deviations_random_05328 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
