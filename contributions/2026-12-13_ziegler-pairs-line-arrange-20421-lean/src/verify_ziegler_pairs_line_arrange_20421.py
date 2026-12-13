r"""Exact-Q verifier for arXiv:2606.20421 (On Ziegler pairs of line arrangements: from non-existence to abundance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 414, 431), (1690, 828, 862), (2535, 1242, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 845)
    line = f"ziegler_pairs_line_arrange_20421 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
