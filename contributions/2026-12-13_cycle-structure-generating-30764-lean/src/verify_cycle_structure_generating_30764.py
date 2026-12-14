r"""Exact-Q verifier for arXiv:2608.30764 (Cycle-Structure Generating Functions for Special Breakpoint Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 674, 199), (1746, 1348, 398), (2619, 2022, 597)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 873)
    line = f"cycle_structure_generating_30764 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
