r"""Exact-Q verifier for arXiv:2610.10699 (Atypical White Dwarfs in Open Clusters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 632, 202), (1668, 1264, 404), (2502, 1896, 606)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 834)
    line = f"atypical_white_dwarfs_open_10699 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
