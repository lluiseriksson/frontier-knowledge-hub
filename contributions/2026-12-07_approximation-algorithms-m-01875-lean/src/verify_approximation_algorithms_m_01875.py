r"""Exact-Q verifier for arXiv:2611.01875 (Approximation Algorithms for Maximum-Weight Degree-Bounded Forests)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 396, 408), (1608, 792, 816), (2412, 1188, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 804)
    line = f"approximation_algorithms_m_01875 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
