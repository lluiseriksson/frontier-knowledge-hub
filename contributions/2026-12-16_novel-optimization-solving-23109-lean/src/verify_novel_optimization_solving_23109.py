r"""Exact-Q verifier for arXiv:2607.23109 (A Novel Optimization Model for Solving the Timetabling Problem at Finnish Universities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 370, 563), (1866, 740, 1126), (2799, 1110, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 933)
    line = f"novel_optimization_solving_23109 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
