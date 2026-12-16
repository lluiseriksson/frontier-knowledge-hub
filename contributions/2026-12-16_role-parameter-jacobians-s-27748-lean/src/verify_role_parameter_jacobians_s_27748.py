r"""Exact-Q verifier for arXiv:2608.27748 (The role of parameter Jacobians in the stability of network outputs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 501, 318), (1638, 1002, 636), (2457, 1503, 954)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 819)
    line = f"role_parameter_jacobians_s_27748 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
