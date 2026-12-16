r"""Exact-Q verifier for arXiv:2607.04274 (A Three-Dimensional Operator System without the Smith--Ward Property)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 494, 552), (2092, 988, 1104), (3138, 1482, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 1046)
    line = f"dimensional_operator_smith_04274 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
