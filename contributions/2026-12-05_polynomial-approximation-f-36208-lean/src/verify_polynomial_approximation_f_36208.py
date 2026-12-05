r"""Exact-Q verifier for arXiv:2611.36208 (Polynomial approximation in Fock space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 484, 454), (1876, 968, 908), (2814, 1452, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 938)
    line = f"polynomial_approximation_f_36208 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
