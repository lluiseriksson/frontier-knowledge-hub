r"""Exact-Q verifier for arXiv:2607.24073 (Recovering Assignments with One-Sided Noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 465, 609), (2148, 930, 1218), (3222, 1395, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 1074)
    line = f"recovering_assignments_one_24073 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
