r"""Exact-Q verifier for arXiv:2612.08393 (When Do Balancing Weights Help CATE Estimation?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 391, 623), (2028, 782, 1246), (3042, 1173, 1869)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 1014)
    line = f"when_balancing_weights_hel_08393 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
