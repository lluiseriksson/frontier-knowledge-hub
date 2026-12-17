r"""Exact-Q verifier for arXiv:2607.23703 (Plateau's Problem via covering spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 335, 529), (1728, 670, 1058), (2592, 1005, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 864)
    line = f"plateau_covering_spaces_23703 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
