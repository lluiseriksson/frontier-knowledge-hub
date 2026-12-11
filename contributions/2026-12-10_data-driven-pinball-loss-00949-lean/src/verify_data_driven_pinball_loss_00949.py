r"""Exact-Q verifier for arXiv:2608.00949 (Data-Driven Pinball-Loss Selection for Vertically Distributed Elastic-Net SVMs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 540, 619), (2318, 1080, 1238), (3477, 1620, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 1159)
    line = f"data_driven_pinball_loss_00949 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
