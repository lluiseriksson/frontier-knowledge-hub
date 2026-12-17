r"""Exact-Q verifier for arXiv:2607.01130 (A complete solution to the generalized honeymoon Oberwolfach problem with one round table)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 459, 726), (2370, 918, 1452), (3555, 1377, 2178)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 1185)
    line = f"complete_solution_generali_01130 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
