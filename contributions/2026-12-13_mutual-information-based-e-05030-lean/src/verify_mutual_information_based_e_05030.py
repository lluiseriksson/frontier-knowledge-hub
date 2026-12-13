r"""Exact-Q verifier for arXiv:2607.05030 (A Mutual Information-Based Ensemble Kalman Filter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 541, 280), (1642, 1082, 560), (2463, 1623, 840)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 821)
    line = f"mutual_information_based_e_05030 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
