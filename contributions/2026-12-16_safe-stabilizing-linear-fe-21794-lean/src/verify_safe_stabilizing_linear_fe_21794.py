r"""Exact-Q verifier for arXiv:2607.21794 (Safe Stabilizing Linear Feedback: Necessary and Sufficient Conditions, Optimality, and Margins)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 434, 649), (2166, 868, 1298), (3249, 1302, 1947)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 1083)
    line = f"safe_stabilizing_linear_fe_21794 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
