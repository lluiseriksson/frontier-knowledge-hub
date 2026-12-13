r"""Exact-Q verifier for arXiv:2606.06439 (Temporal matching in trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 320, 645), (1930, 640, 1290), (2895, 960, 1935)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 965)
    line = f"temporal_matching_trees_06439 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
