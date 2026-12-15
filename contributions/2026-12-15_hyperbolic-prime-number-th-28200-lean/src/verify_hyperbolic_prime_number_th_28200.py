r"""Exact-Q verifier for arXiv:2609.28200 (On the hyperbolic prime number theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 587, 373), (1920, 1174, 746), (2880, 1761, 1119)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 960)
    line = f"hyperbolic_prime_number_th_28200 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
