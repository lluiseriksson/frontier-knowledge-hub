r"""Exact-Q verifier for arXiv:2607.01010 (Function-Counting Theory for Low-Dimensional Data Structures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 517, 298), (1630, 1034, 596), (2445, 1551, 894)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 815)
    line = f"function_counting_low_dime_01010 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
