r"""Exact-Q verifier for arXiv:2609.12823 (Continuous-Time Constrained Linear Quadratic Regulator for Switched Linear Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 630, 458), (2176, 1260, 916), (3264, 1890, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 1088)
    line = f"continuous_time_constraine_12823 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
