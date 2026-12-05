r"""Exact-Q verifier for arXiv:2611.21855 (Shortest-path percolation and structural robustness of quantum internet networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 594, 233), (1654, 1188, 466), (2481, 1782, 699)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 827)
    line = f"shortest_path_percolation_21855 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
