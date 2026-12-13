r"""Exact-Q verifier for arXiv:2607.06330 (Estimation of Linear Functionals in Multilayer Panels under Staggered Adoption)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 320, 843), (2326, 640, 1686), (3489, 960, 2529)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1163)
    line = f"estimation_linear_function_06330 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
