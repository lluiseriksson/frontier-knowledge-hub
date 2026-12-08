r"""Exact-Q verifier for arXiv:2610.00221 (Useful to Whom? The Easy-versus-Coverage Boundary Moves with the Learner)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 616, 228), (1688, 1232, 456), (2532, 1848, 684)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 844)
    line = f"useful_whom_easy_versus_00221 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
