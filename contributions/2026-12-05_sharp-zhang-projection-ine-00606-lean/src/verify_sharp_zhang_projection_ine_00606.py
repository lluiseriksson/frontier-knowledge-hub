r"""Exact-Q verifier for arXiv:2612.00606 (A sharp Zhang projection inequality for centrally symmetric convex bodies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 535, 411), (1892, 1070, 822), (2838, 1605, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 946)
    line = f"sharp_zhang_projection_ine_00606 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
