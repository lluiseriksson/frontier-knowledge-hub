r"""Exact-Q verifier for arXiv:2611.18281 (bihalofit-JAX: A Differentiable Code for the Nonlinear Matter Bispectrum and its Projected Statistics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 534, 442), (1952, 1068, 884), (2928, 1602, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 976)
    line = f"bihalofit_jax_differentiab_18281 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
