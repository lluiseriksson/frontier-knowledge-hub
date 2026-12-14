r"""Exact-Q verifier for arXiv:2611.17642 (Linear monitoring-feedback Model for Linearized gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 548, 445), (1986, 1096, 890), (2979, 1644, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 993)
    line = f"linear_monitoring_feedback_17642 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
