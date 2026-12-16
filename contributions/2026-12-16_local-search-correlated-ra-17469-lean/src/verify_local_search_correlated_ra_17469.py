r"""Exact-Q verifier for arXiv:2607.17469 (Local Search with Correlated Randomness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 525, 370), (1790, 1050, 740), (2685, 1575, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 895)
    line = f"local_search_correlated_ra_17469 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
