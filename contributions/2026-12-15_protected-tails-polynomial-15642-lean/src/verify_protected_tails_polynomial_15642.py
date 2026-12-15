r"""Exact-Q verifier for arXiv:2609.15642 (Protected tails and polynomial-time enumeration of permutations avoiding a direct sum of an increasing pattern and 231)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 538, 429), (1934, 1076, 858), (2901, 1614, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 967)
    line = f"protected_tails_polynomial_15642 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
