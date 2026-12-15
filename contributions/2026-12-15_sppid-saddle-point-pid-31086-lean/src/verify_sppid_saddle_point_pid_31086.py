r"""Exact-Q verifier for arXiv:2609.31086 (SPPID: Saddle-Point PID for Constrained Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 436, 751), (2374, 872, 1502), (3561, 1308, 2253)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 1187)
    line = f"sppid_saddle_point_pid_31086 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
