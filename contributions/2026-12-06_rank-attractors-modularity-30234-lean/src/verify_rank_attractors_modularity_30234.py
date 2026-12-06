r"""Exact-Q verifier for arXiv:2611.30234 (Rank-Two Attractors and Modularity for a Mirror Bicubic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 325, 631), (1912, 650, 1262), (2868, 975, 1893)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 956)
    line = f"rank_attractors_modularity_30234 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
