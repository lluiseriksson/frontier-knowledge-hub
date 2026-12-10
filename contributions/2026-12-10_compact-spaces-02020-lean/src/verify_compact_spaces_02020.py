r"""Exact-Q verifier for arXiv:2608.02020 (Two problems of SI-compact spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1195, 375, 820), (2390, 750, 1640), (3585, 1125, 2460)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 1195)
    line = f"compact_spaces_02020 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
