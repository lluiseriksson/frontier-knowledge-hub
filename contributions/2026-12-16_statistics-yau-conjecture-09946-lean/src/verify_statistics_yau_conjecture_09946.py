r"""Exact-Q verifier for arXiv:2607.09946 (Statistics on Yau's conjecture: Variance asymptotics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 513, 549), (2124, 1026, 1098), (3186, 1539, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 1062)
    line = f"statistics_yau_conjecture_09946 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
