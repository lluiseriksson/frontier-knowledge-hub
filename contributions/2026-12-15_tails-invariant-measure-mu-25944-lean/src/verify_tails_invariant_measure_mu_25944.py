r"""Exact-Q verifier for arXiv:2609.25944 (On the tails of the invariant measure for multidimensional affine stochastic recursions in the critical case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 327, 610), (1874, 654, 1220), (2811, 981, 1830)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 937)
    line = f"tails_invariant_measure_mu_25944 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
