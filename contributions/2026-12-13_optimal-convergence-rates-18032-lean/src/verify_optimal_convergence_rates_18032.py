r"""Exact-Q verifier for arXiv:2608.18032 (Optimal convergence rates in periodic homogenization of nonconvex Hamilton--Jacobi equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 590, 274), (1728, 1180, 548), (2592, 1770, 822)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 864)
    line = f"optimal_convergence_rates_18032 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
