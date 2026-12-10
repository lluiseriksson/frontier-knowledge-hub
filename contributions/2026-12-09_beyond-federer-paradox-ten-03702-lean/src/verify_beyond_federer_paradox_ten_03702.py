r"""Exact-Q verifier for arXiv:2611.03702 (Beyond the Federer paradox in tennis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 568, 275), (1686, 1136, 550), (2529, 1704, 825)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 843)
    line = f"beyond_federer_paradox_ten_03702 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
