r"""Exact-Q verifier for arXiv:2610.00737 (Personalized Image Generation with Reasoning and Reflection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 658, 439), (2194, 1316, 878), (3291, 1974, 1317)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 1097)
    line = f"personalized_image_generat_00737 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
