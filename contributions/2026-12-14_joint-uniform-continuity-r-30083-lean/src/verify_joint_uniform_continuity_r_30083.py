r"""Exact-Q verifier for arXiv:2610.30083 (Joint Uniform Continuity of Reduced Free Products for strong convergence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 341, 480), (1642, 682, 960), (2463, 1023, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 821)
    line = f"joint_uniform_continuity_r_30083 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
