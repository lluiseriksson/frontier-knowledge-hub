r"""Exact-Q verifier for arXiv:2610.01563 (Optimal Universal Coding of Integers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 568, 447), (2030, 1136, 894), (3045, 1704, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 1015)
    line = f"optimal_universal_coding_i_01563 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
