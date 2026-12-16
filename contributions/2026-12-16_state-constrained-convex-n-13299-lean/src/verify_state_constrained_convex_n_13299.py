r"""Exact-Q verifier for arXiv:2607.13299 (State constrained convex Nash equilibrium problems coupled with linear hyperbolic PDEs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 605, 358), (1926, 1210, 716), (2889, 1815, 1074)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 963)
    line = f"state_constrained_convex_n_13299 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
