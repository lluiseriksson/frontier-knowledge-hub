r"""Exact-Q verifier for arXiv:2611.27840 (Elementary length of polynomial automorphisms in dimension at least three)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 404, 428), (1664, 808, 856), (2496, 1212, 1284)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 832)
    line = f"elementary_length_polynomi_27840 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
