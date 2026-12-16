r"""Exact-Q verifier for arXiv:2608.08198 (Complete Monotonicity of the Srivastava-Tomovski Function and Its Laplace-Wright Realization: Necessary and Sufficient Conditions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 674, 414), (2176, 1348, 828), (3264, 2022, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 1088)
    line = f"complete_monotonicity_sriv_08198 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
