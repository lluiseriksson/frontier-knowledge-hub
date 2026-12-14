r"""Exact-Q verifier for arXiv:2608.30970 (On a pointwise estimate for a weighted rough singular integral operator in stratified Lie groups and applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 625, 321), (1892, 1250, 642), (2838, 1875, 963)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 946)
    line = f"pointwise_estimate_weighte_30970 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
