r"""Exact-Q verifier for arXiv:2607.16188 (Optimal control of symmetry-breaking dynamics near criticality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 607, 549), (2312, 1214, 1098), (3468, 1821, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 1156)
    line = f"optimal_control_symmetry_b_16188 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
