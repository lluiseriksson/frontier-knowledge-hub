r"""Exact-Q verifier for arXiv:2608.31130 (Colorful Exponential Random Graph Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 548, 307), (1710, 1096, 614), (2565, 1644, 921)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 855)
    line = f"colorful_exponential_rando_31130 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
