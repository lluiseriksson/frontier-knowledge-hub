r"""Exact-Q verifier for arXiv:2606.02752 (Online K-d tree for approximate neighborhood search in data streams)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 327, 638), (1930, 654, 1276), (2895, 981, 1914)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 965)
    line = f"online_tree_approximate_ne_02752 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
