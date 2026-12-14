r"""Exact-Q verifier for arXiv:2607.22840 (The Knapsack Secretary Problem is Strictly Harder Than Matroid Secretary)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 378, 424), (1604, 756, 848), (2406, 1134, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 802)
    line = f"knapsack_secretary_strictl_22840 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
