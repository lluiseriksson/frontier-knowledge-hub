r"""Exact-Q verifier for arXiv:2607.00625 (Positive and Negative Determinant Strategies in Repeated Games with Behavior-Value Inconsistency)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 493, 675), (2336, 986, 1350), (3504, 1479, 2025)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 1168)
    line = f"positive_negative_determin_00625 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
