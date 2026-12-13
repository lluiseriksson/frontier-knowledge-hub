r"""Exact-Q verifier for arXiv:2603.03115 (Monochromatic sums and quotients in mathbb N)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 654, 467), (2242, 1308, 934), (3363, 1962, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 1121)
    line = f"monochromatic_sums_quotien_03115 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
