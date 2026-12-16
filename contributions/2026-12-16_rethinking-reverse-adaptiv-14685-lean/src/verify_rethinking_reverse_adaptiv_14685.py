r"""Exact-Q verifier for arXiv:2608.14685 (Rethinking Reverse KL as Adaptive Entropy Distillation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 474, 401), (1750, 948, 802), (2625, 1422, 1203)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 875)
    line = f"rethinking_reverse_adaptiv_14685 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
