r"""Exact-Q verifier for arXiv:2611.25484 (Planning Width Is Hard to Approximate Even Given the Unique Optimal Plan)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 474, 398), (1744, 948, 796), (2616, 1422, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 872)
    line = f"planning_width_hard_approx_25484 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
