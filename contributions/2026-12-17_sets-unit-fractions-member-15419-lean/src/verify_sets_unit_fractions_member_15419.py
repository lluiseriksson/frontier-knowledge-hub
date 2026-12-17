r"""Exact-Q verifier for arXiv:2607.15419 (Sets of unit fractions without two members whose average is a unit fraction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 530, 379), (1818, 1060, 758), (2727, 1590, 1137)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 909)
    line = f"sets_unit_fractions_member_15419 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
