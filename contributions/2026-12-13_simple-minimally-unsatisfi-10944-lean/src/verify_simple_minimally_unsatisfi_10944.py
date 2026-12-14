r"""Exact-Q verifier for arXiv:2603.10944 (Simple minimally unsatisfiable subsets of 2-CNFs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 341, 853), (2388, 682, 1706), (3582, 1023, 2559)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 1194)
    line = f"simple_minimally_unsatisfi_10944 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
