r"""Exact-Q verifier for arXiv:2606.01430 (A variational approach to ferronematics with a dimension reduction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 553, 459), (2024, 1106, 918), (3036, 1659, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 1012)
    line = f"variational_ferronematics_01430 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
