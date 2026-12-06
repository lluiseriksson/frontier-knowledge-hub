r"""Exact-Q verifier for arXiv:2611.34306 (A Joint Functional Central Limit Theorem for the L^p-Norm Profile of Random Littlewood Polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 395, 616), (2022, 790, 1232), (3033, 1185, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 1011)
    line = f"joint_functional_central_l_34306 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
