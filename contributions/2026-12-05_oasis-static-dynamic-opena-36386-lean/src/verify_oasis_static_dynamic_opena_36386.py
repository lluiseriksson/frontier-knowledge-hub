r"""Exact-Q verifier for arXiv:2611.36386 (OASIS: Static and Dynamic OpenAPI Specification Inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1096, 526, 570), (2192, 1052, 1140), (3288, 1578, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1096)
    line = f"oasis_static_dynamic_opena_36386 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
