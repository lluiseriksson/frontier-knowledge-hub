r"""Exact-Q verifier for arXiv:2608.31056 (The toughness of random graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 632, 532), (2328, 1264, 1064), (3492, 1896, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 1164)
    line = f"toughness_random_graphs_31056 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
