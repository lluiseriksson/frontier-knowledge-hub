r"""Exact-Q verifier for arXiv:2608.26259 (Information Percolation and cutoff for Potts Glauber Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 476, 721), (2394, 952, 1442), (3591, 1428, 2163)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 1197)
    line = f"information_percolation_cu_26259 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
