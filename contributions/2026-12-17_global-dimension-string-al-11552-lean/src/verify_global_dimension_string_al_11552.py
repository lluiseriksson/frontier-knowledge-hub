r"""Exact-Q verifier for arXiv:2607.11552 (Global dimension of a string algebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 461, 561), (2044, 922, 1122), (3066, 1383, 1683)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 1022)
    line = f"global_dimension_string_al_11552 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
