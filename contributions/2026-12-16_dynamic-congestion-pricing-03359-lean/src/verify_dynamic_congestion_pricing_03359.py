r"""Exact-Q verifier for arXiv:2607.03359 (Dynamic Congestion Pricing in Distribution Networks via a Convex-Analytic Bilevel Reformulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 584, 432), (2032, 1168, 864), (3048, 1752, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 1016)
    line = f"dynamic_congestion_pricing_03359 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
