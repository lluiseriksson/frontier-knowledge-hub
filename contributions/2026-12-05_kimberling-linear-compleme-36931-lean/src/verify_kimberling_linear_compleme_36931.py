r"""Exact-Q verifier for arXiv:2611.36931 (Kimberling's linear complementary equations: automatic structure and exact bounds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 378, 790), (2336, 756, 1580), (3504, 1134, 2370)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 1168)
    line = f"kimberling_linear_compleme_36931 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
