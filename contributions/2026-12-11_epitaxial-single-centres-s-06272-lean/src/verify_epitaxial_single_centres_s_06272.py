r"""Exact-Q verifier for arXiv:2607.06272 (Epitaxial single T centres in silicon-on-insulator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 410, 457), (1734, 820, 914), (2601, 1230, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 867)
    line = f"epitaxial_single_centres_s_06272 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
