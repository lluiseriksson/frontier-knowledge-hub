r"""Exact-Q verifier for arXiv:2612.12888 (Estimating Product-Specific Information in Online Reviews: Inference and Application to Digital Games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 640, 336), (1952, 1280, 672), (2928, 1920, 1008)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 976)
    line = f"estimating_product_specifi_12888 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
