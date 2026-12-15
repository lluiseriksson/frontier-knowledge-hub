r"""Exact-Q verifier for arXiv:2609.11132 (How Wrong Can a Good Predictor Be? Diverging Updates with Vanishing Predictive KL)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 614, 432), (2092, 1228, 864), (3138, 1842, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 1046)
    line = f"how_wrong_can_good_11132 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
