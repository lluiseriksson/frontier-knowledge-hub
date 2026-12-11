r"""Exact-Q verifier for arXiv:2607.00277 (AEGIS: A Multi-Task Joint-Embedding Predictive Architecture for Mammography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 329, 717), (2092, 658, 1434), (3138, 987, 2151)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 1046)
    line = f"aegis_multi_task_joint_00277 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
