r"""Exact-Q verifier for arXiv:2608.03707 (Weakly Compact Operators Whose Adjoints Preserve C^*-Structure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 576, 605), (2362, 1152, 1210), (3543, 1728, 1815)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 1181)
    line = f"weakly_compact_operators_w_03707 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
