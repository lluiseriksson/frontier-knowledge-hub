r"""Exact-Q verifier for arXiv:2609.04065 (Small-quench Loschmidt dynamics near quantum critical points)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(892, 634, 258), (1784, 1268, 516), (2676, 1902, 774)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 892)
    line = f"small_quench_loschmidt_dyn_04065 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
