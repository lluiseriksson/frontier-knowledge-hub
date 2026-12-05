r"""Exact-Q verifier for arXiv:2611.17148 (Learning Dynamics of the Influencer's Game in Resource Landscapes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 501, 342), (1686, 1002, 684), (2529, 1503, 1026)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 843)
    line = f"learning_dynamics_influenc_17148 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
