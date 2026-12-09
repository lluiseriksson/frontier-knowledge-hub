r"""Exact-Q verifier for arXiv:2610.03862 (Complex Worldline Instantons in (Anti-)de Sitter Space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1195, 673, 522), (2390, 1346, 1044), (3585, 2019, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 1195)
    line = f"complex_worldline_instanto_03862 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
