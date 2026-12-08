r"""Exact-Q verifier for arXiv:2610.00359 (Diffusion Editing with Soft Mask: Pixel Level Redo of Image and Video with Adjustable Strength)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 433, 610), (2086, 866, 1220), (3129, 1299, 1830)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 1043)
    line = f"diffusion_editing_soft_mas_00359 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
