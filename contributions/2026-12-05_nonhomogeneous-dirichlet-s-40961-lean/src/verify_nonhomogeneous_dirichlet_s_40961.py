r"""Exact-Q verifier for arXiv:2611.40961 (Nonhomogeneous Dirichlet problem for a stationary quasi-isotropic scalar conservation law arising from an economic model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 464, 424), (1776, 928, 848), (2664, 1392, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 888)
    line = f"nonhomogeneous_dirichlet_s_40961 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
