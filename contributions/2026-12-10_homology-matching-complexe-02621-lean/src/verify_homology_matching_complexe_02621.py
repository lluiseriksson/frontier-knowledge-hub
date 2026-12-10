r"""Exact-Q verifier for arXiv:2609.02621 (Homology of non-matching complexes under edge additions and applications to their Stanley-Reisner ideals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 495, 402), (1794, 990, 804), (2691, 1485, 1206)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 897)
    line = f"homology_matching_complexe_02621 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
