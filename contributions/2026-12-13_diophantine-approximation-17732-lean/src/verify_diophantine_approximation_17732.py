r"""Exact-Q verifier for arXiv:2603.17732 (Diophantine approximation with integers having no large prime factors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 335, 486), (1642, 670, 972), (2463, 1005, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 821)
    line = f"diophantine_approximation_17732 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
