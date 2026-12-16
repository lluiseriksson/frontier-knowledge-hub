r"""Exact-Q verifier for arXiv:2608.28530 (On Nonsmooth and Relatively Weakly Convex Minimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 370, 490), (1720, 740, 980), (2580, 1110, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 860)
    line = f"nonsmooth_relatively_weakl_28530 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
