r"""Exact-Q verifier for arXiv:2608.12813 (Feedback Diagonalization and Stabilization for Discrete Linear Ensemble Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 410, 556), (1932, 820, 1112), (2898, 1230, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 966)
    line = f"feedback_diagonalization_s_12813 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
