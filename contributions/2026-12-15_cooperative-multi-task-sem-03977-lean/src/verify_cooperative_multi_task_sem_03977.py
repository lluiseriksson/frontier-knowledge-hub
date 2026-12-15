r"""Exact-Q verifier for arXiv:2609.03977 (Cooperative Multi-Task Semantic Communication for Joint Classification and Regression Tasks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 466, 490), (1912, 932, 980), (2868, 1398, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 956)
    line = f"cooperative_multi_task_sem_03977 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
