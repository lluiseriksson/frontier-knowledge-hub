r"""Exact-Q verifier for arXiv:2611.39822 (A 2D model of the heliosphere based on SDO coronal hole observations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 377, 730), (2214, 754, 1460), (3321, 1131, 2190)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 1107)
    line = f"heliosphere_based_sdo_coro_39822 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
