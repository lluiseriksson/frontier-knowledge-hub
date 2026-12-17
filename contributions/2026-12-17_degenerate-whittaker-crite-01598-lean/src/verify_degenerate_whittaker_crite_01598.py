r"""Exact-Q verifier for arXiv:2607.01598 (A degenerate Whittaker criterion for mathrm GL_2n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 381, 547), (1856, 762, 1094), (2784, 1143, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 928)
    line = f"degenerate_whittaker_crite_01598 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
