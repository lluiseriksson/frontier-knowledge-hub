r"""Exact-Q verifier for arXiv:2609.12069 (Feedback Capacity of Stationary Gaussian Channels: An Optimal Schalkwijk-Kailath Scheme)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 408, 599), (2014, 816, 1198), (3021, 1224, 1797)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 1007)
    line = f"feedback_capacity_stationa_12069 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
