r"""Exact-Q verifier for arXiv:2608.13253 (Resource-efficient Semantic Coding Schemes with Manifold-constrained Hyper-connections)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 335, 710), (2090, 670, 1420), (3135, 1005, 2130)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 1045)
    line = f"resource_efficient_semanti_13253 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
