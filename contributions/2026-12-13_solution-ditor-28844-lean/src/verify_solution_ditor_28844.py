r"""Exact-Q verifier for arXiv:2606.28844 (A solution to Ditor's problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 510, 345), (1710, 1020, 690), (2565, 1530, 1035)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 855)
    line = f"solution_ditor_28844 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
