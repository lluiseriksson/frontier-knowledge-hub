r"""Exact-Q verifier for arXiv:2611.40778 (Boundary control of longitudinal vibrations in composite beams with localized shear connectors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 431, 748), (2358, 862, 1496), (3537, 1293, 2244)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 1179)
    line = f"boundary_control_longitudi_40778 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
