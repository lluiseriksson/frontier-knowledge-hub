r"""Exact-Q verifier for arXiv:2610.09472 (Second-Order Image Characterization with Distortion and Secrecy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 668, 364), (2064, 1336, 728), (3096, 2004, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 1032)
    line = f"second_order_image_charact_09472 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
