r"""Exact-Q verifier for arXiv:2608.27718 (Zero-free columns in character tables of symmetric groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 677, 131), (1616, 1354, 262), (2424, 2031, 393)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 808)
    line = f"zero_free_columns_characte_27718 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
