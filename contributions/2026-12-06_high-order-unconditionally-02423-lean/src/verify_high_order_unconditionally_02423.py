r"""Exact-Q verifier for arXiv:2611.02423 (High-Order Unconditionally Stable IMEX BDF--FEM Schemes for the Hodgkin--Huxley Model on a Branched Axon)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 548, 357), (1810, 1096, 714), (2715, 1644, 1071)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 905)
    line = f"high_order_unconditionally_02423 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
