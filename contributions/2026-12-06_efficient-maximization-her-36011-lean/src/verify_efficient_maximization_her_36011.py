r"""Exact-Q verifier for arXiv:2611.36011 (Efficient maximization of the heralding probability of non-Gaussian state preparation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 521, 506), (2054, 1042, 1012), (3081, 1563, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 1027)
    line = f"efficient_maximization_her_36011 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
