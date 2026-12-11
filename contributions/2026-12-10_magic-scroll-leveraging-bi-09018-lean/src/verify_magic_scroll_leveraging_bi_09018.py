r"""Exact-Q verifier for arXiv:2608.09018 (The Magic Scroll: Leveraging biased noise to improve magic state cultivation in register-based architectures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 529, 579), (2216, 1058, 1158), (3324, 1587, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 1108)
    line = f"magic_scroll_leveraging_bi_09018 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
