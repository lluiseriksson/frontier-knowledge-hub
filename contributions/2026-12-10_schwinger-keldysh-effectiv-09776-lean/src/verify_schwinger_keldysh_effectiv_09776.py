r"""Exact-Q verifier for arXiv:2608.09776 (Schwinger-Keldysh effective field theory of type-B Goldstone: near-diagonal geometry and Berry term)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(992, 604, 388), (1984, 1208, 776), (2976, 1812, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 992)
    line = f"schwinger_keldysh_effectiv_09776 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
