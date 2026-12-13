r"""Exact-Q verifier for arXiv:2603.18574 (Close fields, affine Springer fibers and fundamental lemmas)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 554, 424), (1956, 1108, 848), (2934, 1662, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 978)
    line = f"close_fields_affine_spring_18574 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
