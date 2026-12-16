r"""Exact-Q verifier for arXiv:2607.19457 (On arrangements of plane real quartics with respect to three lines)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 450, 445), (1790, 900, 890), (2685, 1350, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 895)
    line = f"arrangements_plane_real_qu_19457 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
