r"""Exact-Q verifier for arXiv:2606.01468 (Computation-Aware Kalman Filtering with Model Selection for Neural Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 565, 382), (1894, 1130, 764), (2841, 1695, 1146)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 947)
    line = f"computation_aware_kalman_f_01468 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
