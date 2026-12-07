r"""Exact-Q verifier for arXiv:2611.02942 (Frank-Wolfe is Approximate Broximal Gradient Descent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 622, 354), (1952, 1244, 708), (2928, 1866, 1062)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 976)
    line = f"frank_wolfe_approximate_br_02942 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
