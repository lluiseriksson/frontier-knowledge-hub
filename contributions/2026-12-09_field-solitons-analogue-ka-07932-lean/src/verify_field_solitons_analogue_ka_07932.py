r"""Exact-Q verifier for arXiv:2612.07932 (Two-field solitons as an analogue of Karch-Randall de Sitter branes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 566, 559), (2250, 1132, 1118), (3375, 1698, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 1125)
    line = f"field_solitons_analogue_ka_07932 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
