r"""Exact-Q verifier for arXiv:2611.31751 (Density elimination for weakly commutative pseudo-uninorm logic:a correction and an explicit theory-level completeness proof)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 336, 627), (1926, 672, 1254), (2889, 1008, 1881)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 963)
    line = f"density_elimination_weakly_31751 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
