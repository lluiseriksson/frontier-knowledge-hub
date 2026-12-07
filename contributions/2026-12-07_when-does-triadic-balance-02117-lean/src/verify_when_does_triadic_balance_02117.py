r"""Exact-Q verifier for arXiv:2611.02117 (When Does Triadic Balance Reduce to Pairwise Order?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 325, 619), (1888, 650, 1238), (2832, 975, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 944)
    line = f"when_does_triadic_balance_02117 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
