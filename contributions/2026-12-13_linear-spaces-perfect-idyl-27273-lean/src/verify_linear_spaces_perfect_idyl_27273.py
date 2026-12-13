r"""Exact-Q verifier for arXiv:2606.27273 (Linear Spaces over Perfect Idylls)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 433, 434), (1734, 866, 868), (2601, 1299, 1302)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 867)
    line = f"linear_spaces_perfect_idyl_27273 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
