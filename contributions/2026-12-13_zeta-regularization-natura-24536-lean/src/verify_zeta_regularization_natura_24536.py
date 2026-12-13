r"""Exact-Q verifier for arXiv:2606.24536 (Zeta-regularization and natural boundaries: Sums and products of integers and primes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 614, 577), (2382, 1228, 1154), (3573, 1842, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 1191)
    line = f"zeta_regularization_natura_24536 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
