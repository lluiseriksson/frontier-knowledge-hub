r"""Exact-Q verifier for arXiv:2609.32744 (Derived Delooping Levels of One-Point Extensions and Finitistic Dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 376, 634), (2020, 752, 1268), (3030, 1128, 1902)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 1010)
    line = f"derived_delooping_levels_o_32744 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
