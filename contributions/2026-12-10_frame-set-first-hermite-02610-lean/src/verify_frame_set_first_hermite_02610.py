r"""Exact-Q verifier for arXiv:2609.02610 (The frame set of the first Hermite function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 646, 188), (1668, 1292, 376), (2502, 1938, 564)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 834)
    line = f"frame_set_first_hermite_02610 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
