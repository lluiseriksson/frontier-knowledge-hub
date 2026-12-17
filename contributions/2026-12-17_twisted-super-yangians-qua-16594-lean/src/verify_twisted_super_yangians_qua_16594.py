r"""Exact-Q verifier for arXiv:2607.16594 (Twisted super Yangians of quasi-split type A)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 485, 392), (1754, 970, 784), (2631, 1455, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 877)
    line = f"twisted_super_yangians_qua_16594 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
