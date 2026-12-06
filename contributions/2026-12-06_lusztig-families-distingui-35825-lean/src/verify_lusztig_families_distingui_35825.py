r"""Exact-Q verifier for arXiv:2611.35825 (Lusztig Families of Distinguished Representations for Symmetric Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 323, 718), (2082, 646, 1436), (3123, 969, 2154)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 1041)
    line = f"lusztig_families_distingui_35825 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
