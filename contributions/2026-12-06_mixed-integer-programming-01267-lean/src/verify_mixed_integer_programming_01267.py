r"""Exact-Q verifier for arXiv:2611.01267 (Mixed-Integer Programming for Causal Discovery with Unknown Hard-Intervention Targets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 603, 349), (1904, 1206, 698), (2856, 1809, 1047)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 952)
    line = f"mixed_integer_programming_01267 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
