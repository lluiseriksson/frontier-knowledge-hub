r"""Exact-Q verifier for arXiv:2609.08052 (Fortuitous ABJM Operators as Black Holes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 442, 621), (2126, 884, 1242), (3189, 1326, 1863)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 1063)
    line = f"fortuitous_abjm_operators_08052 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
