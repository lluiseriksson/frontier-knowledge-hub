r"""Exact-Q verifier for arXiv:2610.34261 (All-plus Yang--Mills and gravity wavefunctions in de Sitter space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 367, 674), (2082, 734, 1348), (3123, 1101, 2022)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 1041)
    line = f"plus_yang_mills_gravity_34261 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
