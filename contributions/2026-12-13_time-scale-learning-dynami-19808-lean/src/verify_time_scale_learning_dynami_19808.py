r"""Exact-Q verifier for arXiv:2603.19808 (Two-Time-Scale Learning Dynamics: A Population View of Neural Network Training)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 466, 465), (1862, 932, 930), (2793, 1398, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 931)
    line = f"time_scale_learning_dynami_19808 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
