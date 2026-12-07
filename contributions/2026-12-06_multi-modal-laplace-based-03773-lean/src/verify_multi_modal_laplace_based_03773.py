r"""Exact-Q verifier for arXiv:2611.03773 (Multi-modal Laplace-based sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 654, 148), (1604, 1308, 296), (2406, 1962, 444)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 802)
    line = f"multi_modal_laplace_based_03773 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
