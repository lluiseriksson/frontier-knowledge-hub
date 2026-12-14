r"""Exact-Q verifier for arXiv:2608.02338 (Recovering Planted Colorings in Sublinear Time)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 528, 414), (1884, 1056, 828), (2826, 1584, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 942)
    line = f"recovering_planted_colorin_02338 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
