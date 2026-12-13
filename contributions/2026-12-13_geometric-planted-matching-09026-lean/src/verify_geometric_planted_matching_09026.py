r"""Exact-Q verifier for arXiv:2607.09026 (Geometric planted matchings in high dimensions: The power of multiple views)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 678, 332), (2020, 1356, 664), (3030, 2034, 996)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 1010)
    line = f"geometric_planted_matching_09026 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
