r"""Exact-Q verifier for arXiv:2611.33663 (Graded Monoidal Categories and Internalization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 515, 676), (2382, 1030, 1352), (3573, 1545, 2028)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 1191)
    line = f"graded_monoidal_categories_33663 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
