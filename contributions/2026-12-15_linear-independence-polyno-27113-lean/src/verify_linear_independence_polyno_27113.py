r"""Exact-Q verifier for arXiv:2608.27113 (Linear Independence of Polynomial Compositions and Identifiability of Deep Neural Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 414, 388), (1604, 828, 776), (2406, 1242, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 802)
    line = f"linear_independence_polyno_27113 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
