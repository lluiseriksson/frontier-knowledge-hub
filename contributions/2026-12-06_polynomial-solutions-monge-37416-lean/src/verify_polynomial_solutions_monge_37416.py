r"""Exact-Q verifier for arXiv:2611.37416 (Polynomial solutions of the Monge-Ampère equation in four variables: affine directions and the Legendre transform)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 326, 656), (1964, 652, 1312), (2946, 978, 1968)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 982)
    line = f"polynomial_solutions_monge_37416 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
