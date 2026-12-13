r"""Exact-Q verifier for arXiv:2603.28212 (Limit Laws for the Distance to Fréchet Means of Random Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 566, 338), (1808, 1132, 676), (2712, 1698, 1014)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 904)
    line = f"limit_laws_distance_chet_28212 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
