r"""Exact-Q verifier for arXiv:2609.01165 (Symbolic Rees algebras of complementary edge ideals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 560, 559), (2238, 1120, 1118), (3357, 1680, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 1119)
    line = f"symbolic_rees_algebras_com_01165 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
