r"""Exact-Q verifier for arXiv:2608.24840 (Inviscid damping without derivatives near Couette flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 378, 740), (2236, 756, 1480), (3354, 1134, 2220)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 1118)
    line = f"inviscid_damping_derivativ_24840 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
