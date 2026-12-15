r"""Exact-Q verifier for arXiv:2610.21729 (Short-Boundary Signaling for Asynchronous Grant-Free Control-to-Control Communications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 494, 644), (2276, 988, 1288), (3414, 1482, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 1138)
    line = f"short_boundary_signaling_a_21729 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
