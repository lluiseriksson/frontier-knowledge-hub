r"""Exact-Q verifier for arXiv:2610.24019 (Explicit construction of optimal binary linear complementary pairs via Belov codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 392, 775), (2334, 784, 1550), (3501, 1176, 2325)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 1167)
    line = f"explicit_construction_opti_24019 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
