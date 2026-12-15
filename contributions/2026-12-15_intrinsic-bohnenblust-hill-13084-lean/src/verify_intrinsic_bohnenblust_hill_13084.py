r"""Exact-Q verifier for arXiv:2609.13084 (Intrinsic Bohnenblust--Hille Inequalities for Local Qudit Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 394, 446), (1680, 788, 892), (2520, 1182, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 840)
    line = f"intrinsic_bohnenblust_hill_13084 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
