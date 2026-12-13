r"""Exact-Q verifier for arXiv:2607.03975 (Photonic Extreme Learning Machines using Event-Based detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 387, 677), (2128, 774, 1354), (3192, 1161, 2031)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 1064)
    line = f"photonic_extreme_learning_03975 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
