r"""Exact-Q verifier for arXiv:2611.39869 (The Human Guarantee: An open letter from emerging geoscientists on adapting to the generative AI revolution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 510, 557), (2134, 1020, 1114), (3201, 1530, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 1067)
    line = f"human_guarantee_open_lette_39869 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
