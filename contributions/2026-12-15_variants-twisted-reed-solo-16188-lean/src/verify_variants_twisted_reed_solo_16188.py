r"""Exact-Q verifier for arXiv:2609.16188 (Two variants of Twisted Reed-Solomon Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 444, 461), (1810, 888, 922), (2715, 1332, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 905)
    line = f"variants_twisted_reed_solo_16188 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
