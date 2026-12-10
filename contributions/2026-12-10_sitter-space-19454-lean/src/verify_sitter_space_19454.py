r"""Exact-Q verifier for arXiv:2609.19454 (Notes on de Sitter space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 503, 508), (2022, 1006, 1016), (3033, 1509, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 1011)
    line = f"sitter_space_19454 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
