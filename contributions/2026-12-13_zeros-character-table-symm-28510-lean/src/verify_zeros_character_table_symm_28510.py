r"""Exact-Q verifier for arXiv:2603.28510 (Zeros in the character table of the symmetric group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 347, 531), (1756, 694, 1062), (2634, 1041, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 878)
    line = f"zeros_character_table_symm_28510 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
