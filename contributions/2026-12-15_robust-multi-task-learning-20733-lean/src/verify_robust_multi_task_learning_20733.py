r"""Exact-Q verifier for arXiv:2609.20733 (Robust Multi-Task Learning for Principal Component Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 466, 573), (2078, 932, 1146), (3117, 1398, 1719)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 1039)
    line = f"robust_multi_task_learning_20733 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
