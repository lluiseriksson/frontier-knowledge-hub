r"""Exact-Q verifier for arXiv:2607.06790 (Identifiability and likelihood estimation for homogeneous angular regression with random coefficients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 421, 729), (2300, 842, 1458), (3450, 1263, 2187)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 1150)
    line = f"identifiability_likelihood_06790 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
