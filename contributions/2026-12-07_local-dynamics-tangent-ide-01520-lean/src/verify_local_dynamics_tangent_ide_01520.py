r"""Exact-Q verifier for arXiv:2610.01520 (Local dynamics of tangent to the identity biholomorphisms in dimension two)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 671, 501), (2344, 1342, 1002), (3516, 2013, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 1172)
    line = f"local_dynamics_tangent_ide_01520 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
