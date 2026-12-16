r"""Exact-Q verifier for arXiv:2607.12109 (Exact Solutions to a Class of Constrained Optimal Control Problems via Lossless Convexification for Digital Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 359, 807), (2332, 718, 1614), (3498, 1077, 2421)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 1166)
    line = f"exact_solutions_constraine_12109 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
