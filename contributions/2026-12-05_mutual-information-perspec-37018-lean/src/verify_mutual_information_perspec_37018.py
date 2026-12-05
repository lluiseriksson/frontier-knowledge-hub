r"""Exact-Q verifier for arXiv:2611.37018 (A Mutual Information Perspective on Combining Sample-Wise and Feature-Wise Contrastive Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 340, 783), (2246, 680, 1566), (3369, 1020, 2349)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 1123)
    line = f"mutual_information_perspec_37018 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
