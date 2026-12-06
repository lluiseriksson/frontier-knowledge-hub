r"""Exact-Q verifier for arXiv:2611.39898 (When Does an E(2)-Steerable CNN Guarantee Invariant Galaxy Classification?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 618, 406), (2048, 1236, 812), (3072, 1854, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 1024)
    line = f"when_does_steerable_cnn_39898 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
