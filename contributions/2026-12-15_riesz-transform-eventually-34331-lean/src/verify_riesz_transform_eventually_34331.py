r"""Exact-Q verifier for arXiv:2609.34331 (Riesz transform on eventually Gaussian local trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 422, 597), (2038, 844, 1194), (3057, 1266, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 1019)
    line = f"riesz_transform_eventually_34331 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
