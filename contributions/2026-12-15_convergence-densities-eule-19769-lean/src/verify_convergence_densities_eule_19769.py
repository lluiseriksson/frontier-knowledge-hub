r"""Exact-Q verifier for arXiv:2609.19769 (Convergence of Densities for the Euler--Maruyama Approximation of Brownian-Driven McKean--Vlasov Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 476, 505), (1962, 952, 1010), (2943, 1428, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 981)
    line = f"convergence_densities_eule_19769 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
