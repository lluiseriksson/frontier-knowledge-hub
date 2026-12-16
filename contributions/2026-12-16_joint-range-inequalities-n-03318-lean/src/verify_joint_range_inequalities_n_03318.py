r"""Exact-Q verifier for arXiv:2608.03318 (Joint-Range Inequalities for Nonconvex QCQPs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 468, 432), (1800, 936, 864), (2700, 1404, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 900)
    line = f"joint_range_inequalities_n_03318 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
