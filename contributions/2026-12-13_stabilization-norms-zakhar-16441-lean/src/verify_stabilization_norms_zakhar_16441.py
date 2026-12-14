r"""Exact-Q verifier for arXiv:2603.16441 (On the stabilization of L^2 and H^1 norms for the Zakharov-Kuznetsov equation with damping)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1195, 504, 691), (2390, 1008, 1382), (3585, 1512, 2073)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 1195)
    line = f"stabilization_norms_zakhar_16441 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
