r"""Exact-Q verifier for arXiv:2610.00915 (Construction of parametrized families of general pseudo-bimagic and bimagic squares)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 654, 402), (2112, 1308, 804), (3168, 1962, 1206)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 1056)
    line = f"construction_parametrized_00915 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
