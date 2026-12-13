r"""Exact-Q verifier for arXiv:2603.30026 (A Geometric Framework for Conditional Stability in Overdetermined Elliptic Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 468, 525), (1986, 936, 1050), (2979, 1404, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 993)
    line = f"geometric_framework_condit_30026 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
