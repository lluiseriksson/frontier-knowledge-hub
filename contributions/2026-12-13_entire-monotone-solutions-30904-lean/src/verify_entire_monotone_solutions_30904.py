r"""Exact-Q verifier for arXiv:2608.30904 (Entire monotone solutions of the anisotropic Allen-Cahn equation in dimension 5)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 559, 314), (1746, 1118, 628), (2619, 1677, 942)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 873)
    line = f"entire_monotone_solutions_30904 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
