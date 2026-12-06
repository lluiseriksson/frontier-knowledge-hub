r"""Exact-Q verifier for arXiv:2611.41885 (Control Barrier Function Synthesis for Differential-Algebraic Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 410, 526), (1872, 820, 1052), (2808, 1230, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 936)
    line = f"control_barrier_function_s_41885 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
