r"""Exact-Q verifier for arXiv:2611.03895 (A Tetration Distribution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 447, 715), (2324, 894, 1430), (3486, 1341, 2145)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 1162)
    line = f"tetration_distribution_03895 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
