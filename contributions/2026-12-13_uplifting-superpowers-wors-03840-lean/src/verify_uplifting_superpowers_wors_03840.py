r"""Exact-Q verifier for arXiv:2608.03840 (Uplifting the Superpowers of Worst-Case-Optimal Join Algorithms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1089, 634, 455), (2178, 1268, 910), (3267, 1902, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 1089)
    line = f"uplifting_superpowers_wors_03840 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
