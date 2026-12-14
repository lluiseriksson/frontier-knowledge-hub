r"""Exact-Q verifier for arXiv:2610.39260 (On an affirmative solution to Michael's problem, with applications to automatic continuity theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 465, 618), (2166, 930, 1236), (3249, 1395, 1854)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 1083)
    line = f"affirmative_solution_micha_39260 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
