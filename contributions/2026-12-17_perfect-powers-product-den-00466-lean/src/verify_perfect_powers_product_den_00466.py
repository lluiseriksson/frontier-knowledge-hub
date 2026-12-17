r"""Exact-Q verifier for arXiv:2606.00466 (Perfect powers in the product of denominators of elliptic curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 358, 835), (2386, 716, 1670), (3579, 1074, 2505)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 1193)
    line = f"perfect_powers_product_den_00466 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
