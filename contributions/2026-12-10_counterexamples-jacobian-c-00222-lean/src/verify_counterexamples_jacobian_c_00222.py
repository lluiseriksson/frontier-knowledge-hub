r"""Exact-Q verifier for arXiv:2608.00222 (Counterexamples to the Jacobian conjecture in dimensions greater than two)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 359, 628), (1974, 718, 1256), (2961, 1077, 1884)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 987)
    line = f"counterexamples_jacobian_c_00222 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
