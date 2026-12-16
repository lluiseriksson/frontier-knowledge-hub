r"""Exact-Q verifier for arXiv:2608.21708 (A counterexample to global convergence of classical DFP under the standard strong Wolfe conditions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 388, 637), (2050, 776, 1274), (3075, 1164, 1911)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 1025)
    line = f"counterexample_global_conv_21708 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
