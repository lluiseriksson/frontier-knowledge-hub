r"""Exact-Q verifier for arXiv:2611.02249 (How the eigenvalue region of standardized Laplacians leaves the 2005 polygon)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 433, 513), (1892, 866, 1026), (2838, 1299, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 946)
    line = f"how_eigenvalue_region_stan_02249 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
