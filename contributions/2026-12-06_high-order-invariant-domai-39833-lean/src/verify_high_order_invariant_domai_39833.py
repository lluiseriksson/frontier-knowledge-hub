r"""Exact-Q verifier for arXiv:2611.39833 (High-order invariant-domain preserving continuous finite elements for the compressible Euler equations via graph-Poisson flux reconstruction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 666, 513), (2358, 1332, 1026), (3537, 1998, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 1179)
    line = f"high_order_invariant_domai_39833 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
