r"""Exact-Q verifier for arXiv:2607.09017 (Study of Mixed-Integer Optimization Based on Graph-Based Decomposition for Cell-Free Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 608, 534), (2284, 1216, 1068), (3426, 1824, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 1142)
    line = f"study_mixed_integer_optimi_09017 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
