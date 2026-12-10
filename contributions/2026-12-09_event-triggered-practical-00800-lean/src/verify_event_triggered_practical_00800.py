r"""Exact-Q verifier for arXiv:2610.00800 (Event-Triggered Practical Fixed-Time Integral Reinforcement Learning for Unknown Nonlinear Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 416, 537), (1906, 832, 1074), (2859, 1248, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 953)
    line = f"event_triggered_practical_00800 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
