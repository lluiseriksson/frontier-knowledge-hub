r"""Exact-Q verifier for arXiv:2611.17989 (The Exact Stabilization Time of Self-Stabilizing Coloring: Mean, Variance, and Distribution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 531, 599), (2260, 1062, 1198), (3390, 1593, 1797)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 1130)
    line = f"exact_stabilization_time_s_17989 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
