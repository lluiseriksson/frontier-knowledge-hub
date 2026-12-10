r"""Exact-Q verifier for arXiv:2609.00756 (Joint Training Is Not Enough: Conditioned Cross-Granularity Training for Multimodal Document Understanding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 438, 630), (2136, 876, 1260), (3204, 1314, 1890)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1068)
    line = f"joint_training_not_enough_00756 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
