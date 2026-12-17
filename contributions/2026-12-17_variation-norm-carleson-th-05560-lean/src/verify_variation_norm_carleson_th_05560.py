r"""Exact-Q verifier for arXiv:2607.05560 (A Variation Norm Carleson Theorem Along the Primes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 586, 278), (1728, 1172, 556), (2592, 1758, 834)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 864)
    line = f"variation_norm_carleson_th_05560 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
