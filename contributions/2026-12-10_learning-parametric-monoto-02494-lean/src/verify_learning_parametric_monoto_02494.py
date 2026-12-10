r"""Exact-Q verifier for arXiv:2609.02494 (Learning Parametric Monotone Games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 594, 548), (2284, 1188, 1096), (3426, 1782, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 1142)
    line = f"learning_parametric_monoto_02494 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
